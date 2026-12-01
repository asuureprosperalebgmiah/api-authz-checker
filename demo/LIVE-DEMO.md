# Live demonstration in GitHub Codespaces

This runs the checker against VAmPI (`demo/vampi`) from a fresh copy of the
repository, in a browser, with nothing installed locally.

## Open the codespace

On the repository page: **Code → Codespaces → Create codespace on main**.
The first start takes a few minutes while `.devcontainer.json`
installs Python 3.11 and the dependencies. When the terminal shows a prompt,
it is ready. Every command below is run in that terminal from the repository root.

`demo/demo.sh` prints each real command before it runs it.

## Walkthrough

1. Start the API in secured mode.

       ./demo/demo.sh start

2. Check that the policy covers the API. Expect 5 tested, 9 exempt, 0 uncovered,
   exit code 0.

       ./demo/demo.sh coverage

3. Run the checker. Expect 8 allowed, 24 enforced, no violation, exit code 0.

       ./demo/demo.sh check

   Open `out/demo/report/report.md` from the file explorer, then right-click its
   tab and choose **Open Preview** for the formatted view. `./demo/demo.sh report`
   prints the same report in the terminal.

4. Restart the API in vulnerable mode and run the checker again. Expect 8
   violations (book read and password change, BOLA), exit code 1. The Findings
   section of the report shows the evidence for each one.

       ./demo/demo.sh start vulnerable
       ./demo/demo.sh check

5. Introduce a fault by hand. Restart in secured mode, open
   `demo/vampi/api_views/users.py`, and in `debug()` delete the two lines that
   begin `if not user or not user.admin:` and `return Response(...Only Admins...`.
   Save, restart and check. Expect 2 violations of `debug-endpoint-admin-only`
   (the two ordinary users; an anonymous caller is still refused for having no
   token), exit code 1.

       ./demo/demo.sh start
       ./demo/demo.sh check

   Undo the edit and confirm the API passes again:

       ./demo/demo.sh restore
       ./demo/demo.sh start
       ./demo/demo.sh check

6. Show the safety guard. The checker refuses a non-local address before sending
   any request, exit code 2.

       ./demo/demo.sh guard

7. Stop the API.

       ./demo/demo.sh stop

## The CI gate

The same checks run on GitHub Actions for every push to `main` and every pull
request (`.github/workflows/access-control.yml`). The **Actions** tab shows the
runs listed in `demo/README.md`; each run's summary page contains the report.
**Run workflow** on that tab starts a run by hand.

## After the session

Stop the codespace (**Code → Codespaces → … → Stop codespace**) or delete it, so
it does not use the account's free monthly allowance.
