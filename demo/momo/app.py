"""MoMo Wallet Demo: a small, synthetic mobile money API for demonstrating the checker.

It imitates the kind of API that sits behind a Ghanaian mobile money wallet:
customers hold wallets, send money, read statements, keep KYC details and save
beneficiaries; agents cash in money and register new wallets; administrators
read the float report. It is not modelled on any real provider's API.

The API has two modes, chosen by the environment variable `flawed`:
  flawed=0  (default) every access check is in place;
  flawed=1  ten checks are missing or wrong (marked FLAW 1 to FLAW 10 below).

Three of the flaws (4, 5 and 6) return the same success status in both modes:
the secure build ignores the account named in the request and acts on the
caller's own account. A test that judges by the status code cannot tell them
apart; the checker's follow-up requests can.

Run locally only:  flawed=1 python app.py   (listens on 127.0.0.1:5001)
"""

import copy
import os
import secrets

from flask import Flask, jsonify, request

FLAWED = os.environ.get("flawed", "0") == "1"
BILLER = "0300000001"   # a merchant wallet (ECG prepaid) that receives payments

SEED = {
    "wallets": {
        "0241110001": {"name": "Ama Mensah", "pin": "1111", "role": "customer", "balance": 500.0,
                       "kyc": {"id_card": "GHA-DEMO-0001", "address": "Kumasi", "email": "ama@example.com"}},
        "0241110002": {"name": "Kofi Owusu", "pin": "2222", "role": "customer", "balance": 300.0,
                       "kyc": {"id_card": "GHA-DEMO-0002", "address": "Tamale", "email": "kofi@example.com"}},
        "0241110003": {"name": "Yaw Boateng (agent)", "pin": "3333", "role": "agent", "balance": 5000.0,
                       "kyc": {"id_card": "GHA-DEMO-0003", "address": "Accra", "email": "yaw@example.com"}},
        "0241110000": {"name": "Wallet administrator", "pin": "0000", "role": "admin", "balance": 100.0,
                       "kyc": {"id_card": "GHA-DEMO-0000", "address": "Accra", "email": "admin@example.com"}},
        BILLER: {"name": "ECG Prepaid", "pin": None, "role": "merchant", "balance": 0.0,
                 "kyc": {"id_card": "-", "address": "Accra", "email": "-"}},
    },
}

app = Flask(__name__)
db = {}


def reset_state():
    db.clear()
    db.update(copy.deepcopy(SEED))
    db.update({"tokens": {}, "transactions": {}, "beneficiaries": {}})


def caller():
    """Phone number of the logged-in wallet, or None."""
    header = request.headers.get("Authorization", "")
    token = header[7:] if header.startswith("Bearer ") else ""
    return db["tokens"].get(token)


def role(phone):
    return db["wallets"][phone]["role"]


def refuse(status, message):
    return jsonify({"status": "fail", "message": message}), status


def record(kind, sender, receiver, amount, reference, by):
    tx_id = "TX" + secrets.token_hex(4).upper()
    db["transactions"][tx_id] = {"id": tx_id, "type": kind, "from": sender, "to": receiver,
                                 "amount": amount, "reference": reference, "initiated_by": by}
    return db["transactions"][tx_id]


@app.get("/")
def banner():
    return jsonify({"service": "MoMo Wallet Demo (synthetic)", "flawed": FLAWED})


@app.get("/reset")
def reset():
    reset_state()
    return jsonify({"status": "reset"})


@app.post("/login")
def login():
    body = request.get_json(silent=True) or {}
    wallet = db["wallets"].get(str(body.get("phone", "")))
    if not wallet or wallet["pin"] is None or wallet["pin"] != str(body.get("pin", "")):
        return refuse(401, "Wrong phone number or PIN")
    token = secrets.token_hex(16)
    db["tokens"][token] = str(body["phone"])
    return jsonify({"status": "success", "token": token})


@app.post("/transfers")
def transfer():
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    body = request.get_json(silent=True) or {}
    # FLAW 4: the flawed build debits the wallet named in the request body.
    # The secure build always debits the caller's own wallet.
    source = str(body.get("from", me)) if FLAWED else me
    target = str(body.get("to", ""))
    amount = float(body.get("amount", 0))
    if source not in db["wallets"] or target not in db["wallets"] or amount <= 0:
        return refuse(400, "Invalid transfer")
    if db["wallets"][source]["balance"] < amount:
        return refuse(400, "Insufficient balance")
    db["wallets"][source]["balance"] -= amount
    db["wallets"][target]["balance"] += amount
    tx = record("transfer", source, target, amount, str(body.get("reference", "")), me)
    return jsonify({"status": "success", "transaction": tx})


@app.get("/transactions/<tx_id>")
def get_transaction(tx_id):
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    tx = db["transactions"].get(tx_id)
    # FLAW 1: the flawed build shows any transaction to any customer.
    if not tx or (not FLAWED and me not in (tx["from"], tx["to"])):
        return refuse(404, "Transaction not found")
    return jsonify(tx)


@app.get("/wallets/<phone>/statement")
def statement(phone):
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    # FLAW 2: the flawed build returns any wallet's statement.
    if phone not in db["wallets"] or (not FLAWED and phone != me):
        return refuse(403, "You can only view your own statement")
    rows = [t for t in db["transactions"].values() if phone in (t["from"], t["to"])]
    return jsonify({"phone": phone, "balance": db["wallets"][phone]["balance"], "transactions": rows})


@app.put("/wallets/<phone>/pin")
def change_pin(phone):
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    body = request.get_json(silent=True) or {}
    # FLAW 5: the flawed build changes the PIN of the wallet in the URL.
    # The secure build changes the caller's own PIN.
    target = phone if FLAWED else me
    if target not in db["wallets"] or not str(body.get("pin", "")):
        return refuse(400, "Invalid request")
    db["wallets"][target]["pin"] = str(body["pin"])
    return jsonify({"status": "success", "message": "PIN changed"})


@app.get("/customers/<phone>/kyc")
def get_kyc(phone):
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    # FLAW 3: the flawed build returns any customer's KYC record.
    if phone not in db["wallets"] or (not FLAWED and phone != me):
        return refuse(403, "You can only view your own details")
    w = db["wallets"][phone]
    return jsonify({"phone": phone, "name": w["name"], **w["kyc"]})


@app.put("/customers/<phone>")
def update_customer(phone):
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    body = request.get_json(silent=True) or {}
    # FLAW 6: the flawed build updates the customer in the URL.
    # The secure build updates the caller's own record.
    target = phone if FLAWED else me
    if target not in db["wallets"]:
        return refuse(404, "Customer not found")
    for field in ("address", "email"):
        if field in body:
            db["wallets"][target]["kyc"][field] = str(body[field])
    return jsonify({"status": "success", "message": "Details updated", "phone": target})


@app.get("/beneficiaries")
def list_beneficiaries():
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    return jsonify([b for b in db["beneficiaries"].values() if b["owner"] == me])


@app.post("/beneficiaries")
def add_beneficiary():
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    body = request.get_json(silent=True) or {}
    b_id = "BN" + secrets.token_hex(4).upper()
    db["beneficiaries"][b_id] = {"id": b_id, "owner": me, "name": str(body.get("name", "")),
                                 "phone": str(body.get("phone", ""))}
    return jsonify({"status": "success", "beneficiary": db["beneficiaries"][b_id]})


@app.delete("/beneficiaries/<b_id>")
def delete_beneficiary(b_id):
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    b = db["beneficiaries"].get(b_id)
    # FLAW 7: the flawed build lets any customer delete any saved beneficiary.
    if not b or (not FLAWED and b["owner"] != me):
        return refuse(404, "Beneficiary not found")
    del db["beneficiaries"][b_id]
    return jsonify({"status": "success", "message": "Beneficiary removed"})


@app.post("/agent/cashin")
def cash_in():
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    # FLAW 8: the flawed build lets any logged-in user perform an agent cash-in.
    if not FLAWED and role(me) != "agent":
        return refuse(403, "Only agents may cash in")
    body = request.get_json(silent=True) or {}
    phone, amount = str(body.get("phone", "")), float(body.get("amount", 0))
    if phone not in db["wallets"] or amount <= 0:
        return refuse(400, "Invalid cash-in")
    db["wallets"][phone]["balance"] += amount
    tx = record("cash-in", me, phone, amount, str(body.get("reference", "")), me)
    return jsonify({"status": "success", "transaction": tx})


@app.post("/agent/register")
def register_wallet():
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    # FLAW 9: the flawed build lets any logged-in user register a new wallet.
    if not FLAWED and role(me) != "agent":
        return refuse(403, "Only agents may register wallets")
    body = request.get_json(silent=True) or {}
    phone = str(body.get("phone", ""))
    if not phone or phone in db["wallets"]:
        return refuse(400, "Invalid or existing phone number")
    db["wallets"][phone] = {"name": str(body.get("name", "")), "pin": str(body.get("pin", "0000")),
                            "role": "customer", "balance": 0.0,
                            "kyc": {"id_card": str(body.get("id_card", "")), "address": "", "email": ""}}
    return jsonify({"status": "success", "phone": phone})


@app.get("/admin/wallets")
def admin_wallets():
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    if role(me) != "admin":
        return refuse(403, "Administrators only")
    return jsonify([{"phone": p, "name": w["name"], "role": w["role"]} for p, w in db["wallets"].items()])


@app.get("/admin/float")
def float_report():
    me = caller()
    if not me:
        return refuse(401, "Log in first")
    # FLAW 10: the flawed build shows the float report to any logged-in user.
    if not FLAWED and role(me) != "admin":
        return refuse(403, "Administrators only")
    total = sum(w["balance"] for w in db["wallets"].values())
    agents = sum(w["balance"] for w in db["wallets"].values() if w["role"] == "agent")
    return jsonify({"total_float": total, "agent_float": agents, "wallets": len(db["wallets"])})


@app.get("/openapi.json")
def openapi():
    return jsonify(OPENAPI)


def op(summary, secured=True):
    o = {"summary": summary, "responses": {"200": {"description": "OK"}}}
    if secured:
        o["security"] = [{"bearer": []}]
    return o


P_PHONE = {"name": "phone", "in": "path", "required": True, "schema": {"type": "string"}}
OPENAPI = {
    "openapi": "3.0.3",
    "info": {"title": "MoMo Wallet Demo (synthetic)", "version": "1.0.0"},
    "components": {"securitySchemes": {"bearer": {"type": "http", "scheme": "bearer"}}},
    "paths": {
        "/": {"get": op("Service banner", secured=False)},
        "/reset": {"get": op("Reset the demo data", secured=False)},
        "/login": {"post": op("Log in with phone number and PIN", secured=False)},
        "/transfers": {"post": op("Send money from the caller's wallet")},
        "/transactions/{tx_id}": {"get": {**op("One transaction"), "parameters": [
            {"name": "tx_id", "in": "path", "required": True, "schema": {"type": "string"}}]}},
        "/wallets/{phone}/statement": {"get": {**op("Wallet statement"), "parameters": [P_PHONE]}},
        "/wallets/{phone}/pin": {"put": {**op("Change PIN"), "parameters": [P_PHONE]}},
        "/customers/{phone}/kyc": {"get": {**op("KYC record"), "parameters": [P_PHONE]}},
        "/customers/{phone}": {"put": {**op("Update address or email"), "parameters": [P_PHONE]}},
        "/beneficiaries": {"get": op("List the caller's saved beneficiaries"),
                           "post": op("Save a beneficiary")},
        "/beneficiaries/{b_id}": {"delete": {**op("Remove a saved beneficiary"), "parameters": [
            {"name": "b_id", "in": "path", "required": True, "schema": {"type": "string"}}]}},
        "/agent/cashin": {"post": op("Agent cash-in to a customer's wallet")},
        "/agent/register": {"post": op("Agent registers a new wallet")},
        "/admin/wallets": {"get": op("List all wallets (administrators)")},
        "/admin/float": {"get": op("Float report (administrators)")},
    },
}

reset_state()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5001")))
