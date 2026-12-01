# Demonstration service for the CI gate

`demo/vampi/` is a copy of VAmPI (https://github.com/erev0s/VAmPI, MIT licence,
see `demo/vampi/LICENSE`) at commit `f16052dce83f05847133ec98f01c5193a41de7d8`,
the same commit used in the evaluation. It stands in for "your API" so that the
workflow in `.github/workflows/access-control.yml` has a service to build and test.

The workflow runs in secured mode (`vulnerable=0`). Changes to the service are
made by ordinary commits, so each build in the Actions history shows the effect
of one code change on the checker's verdict:

1. The unmodified secured build exposes `GET /users/v1/_debug`, which lists every
   account with its password, to any caller. The checker reports three violations
   of `debug-endpoint-admin-only` and the build fails.
2. Restricting `_debug` to administrators removes them, and the build passes.
3. A change in `update_email` that looks the user up by the username in the URL
   instead of the token (the OBJ-SRC fault of mutant `vampi-08`) lets any user
   change any other user's email. The API still answers HTTP 204, as it did before
   the change, so the status code shows nothing wrong; the follow-up oracle sees the
   other user's stored email change, and the build fails.
