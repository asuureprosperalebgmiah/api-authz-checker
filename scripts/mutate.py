"""Generate access-control mutants as defined in evaluation/MUTATION_PROTOCOL.md.

    python scripts/mutate.py vampi  <VAmPI source root>  --out evaluation/mutants-vampi.json
    python scripts/mutate.py crapi  <crAPI services/workshop root> --spec specs/crapi-1.1.5-openapi.json \
                                    --out evaluation/mutants-crapi.json

The generator finds every match of every operator pattern inside the request
handlers of operations listed in the application's OpenAPI description, and
writes one mutant per match: the file, the line number, the original line and
the mutated line. Nothing is added or removed by hand. Each mutant changes one
line, so applying or reverting it is a single line replacement.

    python scripts/mutate.py apply <mutants.json> <mutant id> <source root>
    python scripts/mutate.py revert <mutants.json> <mutant id> <source root>
"""

import argparse
import ast
import json
import re
import sys
from pathlib import Path

import yaml

# Operator patterns (section 4 of the protocol). Each entry:
#   (operator, applies to, regex on the line, replacement)
# "applies to" is "vampi", "crapi" or "both".
PATTERNS = [
    ("AUTHN-SKIP", "vampi", r'^(\s*)if "error" in resp:\s*$', r"\1if False:"),
    ("AUTHN-SKIP", "crapi", r"^(\s*)@jwt_auth_required\s*$", r"\1# @jwt_auth_required  (mutant: removed)"),
    ("OWN-DROP", "both", r"filter_by\(user=user, ", "filter_by("),
    ("OWN-DROP", "crapi", r"\.filter\(user=user\)", ".all()"),
    ("OWN-DROP", "crapi", r"\.filter\(mechanic__user=user\)", ".all()"),
    ("OWN-CMP", "crapi", r"^(\s*)if user != \w+\.user:\s*$", r"\1if False:"),
    ("ROLE-DROP", "vampi", r"^(\s*)if user\.admin:\s*$", r"\1if True:"),
    ("ROLE-DROP", "crapi", r"user\.role != [\w.]+", "False"),
    ("ROLE-NEG", "vampi", r"^(\s*)if user\.admin:\s*$", r"\1if not user.admin:"),
]
# OBJ-SRC needs the handler's path parameter, so it is applied separately.
OBJ_SRC = r"username=resp\['sub'\]"
# TOKEN-TRUST targets the central token check, outside the handlers.
TOKEN_TRUST = {
    "vampi": ("models/user_model.py",
              r"""jwt\.decode\(auth_token, vuln_app\.app\.config\.get\('SECRET_KEY'\), algorithms=\["HS256"\]\)""",
              """jwt.decode(auth_token, vuln_app.app.config.get('SECRET_KEY'), algorithms=["HS256"], options={"verify_signature": False})"""),
    "crapi": ("utils/jwt.py",
              r"^(\s*)if response_status_code == status\.HTTP_200_OK:\s*$", r"\1if True:"),
}


def vampi_scope(root):
    """In-scope line ranges: handler functions named by operationId, minus the
    bodies of `if vuln:` branches (already faulty in the secured build)."""
    spec = yaml.safe_load((root / "openapi_specs/openapi3.yml").read_text())
    handlers = {}
    for path, ops in spec["paths"].items():
        for method, op in ops.items():
            if isinstance(op, dict) and "operationId" in op:
                mod, func = op["operationId"].rsplit(".", 1)
                handlers.setdefault(mod.replace(".", "/") + ".py", {})[func] = (method.upper(), path)
    scope = {}
    for rel, funcs in handlers.items():
        tree = ast.parse((root / rel).read_text())
        for node in tree.body:
            if isinstance(node, ast.FunctionDef) and node.name in funcs:
                lines = set(range(node.lineno, node.end_lineno + 1))
                for sub in ast.walk(node):
                    if isinstance(sub, ast.If) and isinstance(sub.test, ast.Name) and sub.test.id == "vuln":
                        for stmt in sub.body:
                            lines -= set(range(stmt.lineno, stmt.end_lineno + 1))
                params = [a.arg for a in node.args.args]
                scope.setdefault(rel, []).append(
                    {"handler": node.name, "operation": " ".join(funcs[node.name]),
                     "lines": lines, "params": params})
    return scope


def crapi_scope(root, spec_path):
    """In-scope line ranges: the get/post/put/delete methods of the view classes
    that serve operations in the OpenAPI description (decorator lines included)."""
    spec = json.loads(Path(spec_path).read_text())
    ops = [(m.upper(), p) for p, d in spec["paths"].items() for m in d
           if m in ("get", "post", "put", "delete", "patch") and p.startswith("/workshop/")]
    prefixes = dict(re.findall(r'path\("([^"]+)", include\("crapi\.(\w+)\.urls"\)\)',
                               (root / "crapi/urls.py").read_text()))
    routes = []   # (full regex, module, class)
    for prefix, app in prefixes.items():
        text = (root / f"crapi/{app}/urls.py").read_text()
        for rx, mod, cls in re.findall(r're_path\(\s*r"([^"]*)",\s*(\w+)\.(\w+)\.as_view', text, re.S):
            routes.append(("^/workshop/" + prefix + rx.lstrip("^"), app, cls))
    wanted = {}
    for method, path in ops:
        concrete = re.sub(r"\{[^}]+\}", "1", path.split("?")[0])
        for rx, app, cls in routes:
            if re.match(rx, concrete):
                wanted.setdefault(f"crapi/{app}/views.py", {}).setdefault(cls, {})[method.lower()] = f"{method} {path}"
                break   # Django uses the first matching route
    scope = {}
    for rel, classes in wanted.items():
        tree = ast.parse((root / rel).read_text())
        for node in tree.body:
            if isinstance(node, ast.ClassDef) and node.name in classes:
                for fn in node.body:
                    if isinstance(fn, ast.FunctionDef) and fn.name in classes[node.name]:
                        start = min([d.lineno for d in fn.decorator_list] + [fn.lineno])
                        scope.setdefault(rel, []).append(
                            {"handler": f"{node.name}.{fn.name}",
                             "operation": classes[node.name][fn.name],
                             "lines": set(range(start, fn.end_lineno + 1)), "params": []})
    return scope


def generate(app, root, spec=None):
    root = Path(root)
    scope = vampi_scope(root) if app == "vampi" else crapi_scope(root, spec)
    mutants = []

    def add(op, rel, n, before, after, handler, operation):
        mutants.append({"id": f"{app}-{len(mutants) + 1:02d}", "app": app, "operator": op,
                        "file": rel, "line": n, "handler": handler, "operation": operation,
                        "before": before, "after": after})

    for rel, handlers in sorted(scope.items()):
        lines = (root / rel).read_text().splitlines()
        for h in sorted(handlers, key=lambda h: min(h["lines"])):
            for n in sorted(h["lines"]):
                line = lines[n - 1]
                for op, where, rx, rep in PATTERNS:
                    if where in (app, "both") and re.search(rx, line):
                        add(op, rel, n, line, re.sub(rx, rep, line), h["handler"], h["operation"])
                if app == "vampi" and re.search(OBJ_SRC, line):
                    for p in h["params"]:
                        add("OBJ-SRC", rel, n, line, re.sub(OBJ_SRC, f"username={p}", line),
                            h["handler"], h["operation"])
    rel, rx, rep = TOKEN_TRUST[app]
    for n, line in enumerate((root / rel).read_text().splitlines(), 1):
        if re.search(rx, line):
            add("TOKEN-TRUST", rel, n, line, re.sub(rx, rep, line), "token verification", "all")
    return mutants


def swap(mutants_file, mid, root, forward):
    m = next(m for m in json.loads(Path(mutants_file).read_text())["mutants"] if m["id"] == mid)
    path = Path(root) / m["file"]
    lines = path.read_text().split("\n")
    old, new = (m["before"], m["after"]) if forward else (m["after"], m["before"])
    if lines[m["line"] - 1] != old:
        sys.exit(f"{mid}: line {m['line']} of {m['file']} does not match; refusing to change it")
    lines[m["line"] - 1] = new
    path.write_text("\n".join(lines))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["vampi", "crapi", "apply", "revert"])
    p.add_argument("args", nargs="+")
    p.add_argument("--spec")
    p.add_argument("--out")
    a = p.parse_args()
    if a.command in ("apply", "revert"):
        swap(a.args[0], a.args[1], a.args[2], a.command == "apply")
        return
    mutants = generate(a.command, a.args[0], a.spec)
    doc = {"protocol": "evaluation/MUTATION_PROTOCOL.md", "generator": "scripts/mutate.py",
           "source": a.args[0], "mutants": mutants}
    text = json.dumps(doc, indent=2) + "\n"
    if a.out:
        Path(a.out).write_text(text)
    print(f"{len(mutants)} mutants")
    for m in mutants:
        print(f"{m['id']}  {m['operator']:11} {m['file']}:{m['line']}  {m['handler']}  ({m['operation']})")


if __name__ == "__main__":
    main()
