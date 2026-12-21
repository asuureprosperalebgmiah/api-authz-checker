"""Apply one mutant from the evaluation to a copy of the demo API, for the viva demo workflow.

    python scripts/apply_demo_fault.py evaluation/mutants-vampi.json vampi-08 <copy of demo/vampi>

scripts/mutate.py applies a mutant by line number, which fits the VAmPI commit used in
the evaluation. demo/vampi has since gained the administrator check on the debug endpoint
(CI run #2), so its line numbers differ. This script finds the mutant's original line by its
text inside the mutant's handler function and replaces it with the mutated line. It refuses
unless the original line occurs exactly once in that function. It is part of the demonstration
harness, not of the checker.
"""

import ast
import json
import sys
import warnings
from pathlib import Path


def main() -> int:
    mutants_file, mutant_id, root = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    data = json.loads(Path(mutants_file).read_text(encoding="utf-8"))
    mutants = data["mutants"] if isinstance(data, dict) else data
    m = next((x for x in mutants if x["id"] == mutant_id), None)
    if m is None:
        print(f"{mutant_id}: no such mutant")
        return 1
    path = root / m["file"]
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    warnings.filterwarnings("ignore", category=SyntaxWarning)  # VAmPI's own regex strings
    tree = ast.parse("".join(lines))
    func = next((n for n in ast.walk(tree)
                 if isinstance(n, ast.FunctionDef) and n.name == m["handler"]), None)
    if func is None:
        print(f"{mutant_id}: handler {m['handler']} not found in {m['file']}")
        return 1
    hits = [i for i in range(func.lineno - 1, func.end_lineno)
            if lines[i].rstrip("\n") == m["before"]]
    if len(hits) != 1:
        print(f"{mutant_id}: expected the original line once in {m['handler']}, found {len(hits)}")
        return 1
    i = hits[0]
    lines[i] = m["after"] + "\n"
    path.write_text("".join(lines), encoding="utf-8")
    print(f"{mutant_id} ({m['operator']}, {m['operation']}): {m['file']} line {i + 1}")
    print(f"  before: {m['before'].strip()}")
    print(f"  after:  {m['after'].strip()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
