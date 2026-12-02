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

   Open `out/demo/vampi/report/report.md` from the file explorer, then right-click its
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

## The MoMo Wallet Demo (a Ghanaian scenario)

`demo/momo` is a small, synthetic mobile money API written for this project. It
is not modelled on any real provider. It has four accounts: two customers (Ama,
0241110001, and Kofi, 0241110002), an agent (Yaw) and an administrator. In its
flawed mode, ten access checks are missing or wrong (`FLAW 1` to `FLAW 10` in
`demo/momo/app.py`). The scenario is an attacker who holds one ordinary
customer account and tries to reach other customers' data and money.

1. Start the wallet in secure mode and check it. Expect 16 operations (10 tested,
   6 exempt, 0 uncovered), then 17 allowed, 68 enforced, no violation, exit code 0.

       ./demo/demo.sh momo start
       ./demo/demo.sh momo coverage
       ./demo/demo.sh momo check

2. Restart it in flawed mode and check again. Expect 51 violations, exit code 1:
   each of the seven object-level flaws is found for both customers' wallets as
   the other three accounts, and each of the three function-level flaws as the
   three accounts without the role.

       ./demo/demo.sh momo start flawed
       ./demo/demo.sh momo check

   The report is in `out/demo/momo/report/report.md`.

| # | Flaw in the flawed build | Rule | How the checker confirms it | HTTP, secure then flawed |
|---|---|---|---|---|
| 1 | Any customer can open another's transaction | transaction-read-owner-only | Ama's marker appears in the response | 404, then 200 |
| 2 | Any customer can read another's statement | statement-read-owner-only | marker in the response | 403, then 200 |
| 3 | Any customer can read another's KYC record | kyc-read-owner-only | marker in the response | 403, then 200 |
| 4 | **A customer can send money from another's wallet** | transfer-from-own-wallet-only | Ama's own statement shows the transfer | **200, then 200** |
| 5 | **A customer can change another's PIN** | pin-change-self-only | Ama's original PIN no longer logs in | **200, then 200** |
| 6 | **A customer can change another's email** | details-update-self-only | Ama's KYC record shows the new email | **200, then 200** |
| 7 | Any customer can delete another's saved beneficiary | beneficiary-delete-owner-only | Ama's list no longer shows it | 404, then 200 |
| 8 | A customer can perform an agent cash-in | cashin-agent-only | the cash-in appears on the wallet statement | 403, then 200 |
| 9 | A customer can register a new wallet | register-agent-only | the new wallet appears in the administrator's list | 403, then 200 |
| 10 | Any logged-in user can read the float report | float-report-admin-only | the report's `total_float` field appears | 403, then 200 |

For flaws 4, 5 and 6 the secure build ignores the account named in the request
and acts on the caller's own account, answering 200 in both builds. A check that
judged by the status code could not tell the two builds apart; the checker's
follow-up requests can.

3. Stop the wallet: `./demo/demo.sh momo stop`.

## The CI gate

The same checks run on GitHub Actions for every push to `main` and every pull
request (`.github/workflows/access-control.yml`). The **Actions** tab shows the
runs listed in `demo/README.md`; each run's summary page contains the report. A second
job, `momo`, checks the MoMo Wallet Demo on every build: the secure build must pass and
the flawed build must be caught with exit code 1.
**Run workflow** on that tab starts a run by hand.

## After the session

Stop the codespace (**Code → Codespaces → … → Stop codespace**) or delete it, so
it does not use the account's free monthly allowance.
