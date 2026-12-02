# MoMo Wallet Demo

A small, synthetic mobile money API written to show the checker on a Ghanaian
scenario. It is not modelled on any real provider's API, and it runs locally only.

- `flawed=0 python app.py` starts the secure build on 127.0.0.1:5001.
- `flawed=1 python app.py` starts the build with ten planted access-control
  flaws, marked `FLAW 1` to `FLAW 10` in `app.py`.
- `PORT=5002` changes the port.

Its target profile is `targets/momo.yaml` and its intended policy is
`policies/momo-policy.yaml`. The walkthrough and the list of flaws are in
`demo/LIVE-DEMO.md`; `./demo/demo.sh momo start` runs it.

The account numbers and ID card numbers in the seed data are invented
(`GHA-DEMO-0001` and so on).
