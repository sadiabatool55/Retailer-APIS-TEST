from flask import Flask, render_template, jsonify
import random
import requests

app = Flask(__name__)

BASE_URL = "http://54.89.241.89:5000"

# ---------- Helper Function ----------
def safe_post(url, payload, headers):
    """Helper to send POST request and format response"""
    try:
        response = requests.post(url, json=payload, headers=headers)
        try:
            data = response.json()
        except:
            data = {"raw_response": response.text}

        # Mark success if contains word SUCCESS
        if "SUCCESS" in str(data).upper():
            data["http_status"] = 200

        return {
            "request_url": url,
            "request_payload": payload,
            "response_status_code": response.status_code,
            "response": data
        }
    except Exception as e:
        return {
            "request_url": url,
            "request_payload": payload,
            "error": str(e)
        }

# ---------- API Call Functions ----------
def call_login_api():
    """Call login API to get X-Hash"""
    login_url = f"{BASE_URL}/login"
    payload = {
        "msisdn": "1010@923355923388",
        "pin": "12121"
    }
    result = safe_post(login_url, payload, {})
    x_hash = None
    if isinstance(result.get("response"), dict):
        resp = result["response"]
        x_hash = resp.get("x-hash") or resp.get("X-Hash-Value") or resp.get("XHash")
    return x_hash, result

def call_mato_ibft_inquiry_api(x_hash):
    url = "https://rgw.8798-f464fa20.eu-de.ri1.apiconnect.appdomain.cloud/tmfb/dev-catalog/OTCIBFT/Inquiry"
    headers = {
        "X-Hash-Value": x_hash,
        "X-Channel": "retailergateway",
        "X-IBM-Client-Id": "924726a273f72a75733787680810c4e4",
        "X-IBM-Client-Secret": "7154c95b3351d88cb31302f297eb5a9c",
        "accept": "application/json",
        "content-type": "application/json"
    }
    payload = {
        "Amount": "1",
        "AccountNumber": "00020000011005325",
        "BankTitle": "MOD",
        "SenderCNIC": "3234345675432",
        "SenderMSISDN": "923481565391",
        "ReceiverMSISDN": "923139282625",
        "BankShortName": "MOD",
        "TransactionPurpose": "0350"
    }
    return safe_post(url, payload, headers)

def call_mato_ibft_transfer_api(x_hash, quote_id):
    url = "https://rgw.8798-f464fa20.eu-de.ri1.apiconnect.appdomain.cloud/tmfb/dev-catalog/OTCIBFT/Transfer"
    headers = {
        "X-Hash-Value": x_hash,
        "X-Channel": "retailergateway",
        "X-IBM-Client-Id": "924726a273f72a75733787680810c4e4",
        "X-IBM-Client-Secret": "7154c95b3351d88cb31302f297eb5a9c",
        "accept": "application/json",
        "content-type": "application/json"
    }
    payload = {
        "Amount": "1",
        "AccountNumber": "00020000011005325",
        "BankTitle": "MOD",
        "SenderCNIC": "3234345675432",
        "SenderMSISDN": "923481565391",
        "ReceiverMSISDN": "923139282625",
        "BankShortName": "MOD",
        "TransactionPurpose": "0350",
        "MPOS": "1111@923355923388",
        "QuoteID": quote_id
    }
    return safe_post(url, payload, headers)

def call_cash_deposit_api(x_hash):
    url = "https://rgw.8798-f464fa20.eu-de.ri1.apiconnect.appdomain.cloud/tmfb/dev-catalog/CashDeposit/CashDeposit"
    headers = {
        "X-Hash-Value": x_hash,
        "X-IBM-Client-Id": "924726a273f72a75733787680810c4e4",
        "X-IBM-Client-Secret": "7154c95b3351d88cb31302f297eb5a9c",
        "X-Channel": "retailergateway",
        "Content-Type": "application/json",
        "MPOS": "1111@923355923388"
    }
    payload = {
        "Amount": "50",
        "MSISDN": "923355923388",
        "MPOS": "1111@923355923388"
    }
    return safe_post(url, payload, headers)

def call_cash_withdrawal_api(x_hash):
    url = "https://rgw.8798-f464fa20.eu-de.ri1.apiconnect.appdomain.cloud/tmfb/dev-catalog/CashWithdrawal/CashWithdrawal"
    headers = {
        "X-Hash-Value": x_hash,
        "X-IBM-Client-Id": "924726a273f72a75733787680810c4e4",
        "X-IBM-Client-Secret": "7154c95b3351d88cb31302f297eb5a9c",
        "X-Channel": "retailergateway",
        "accept": "application/json",
        "content-type": "application/json"
    }
    payload = {
        "Amount": "5",
        "MSISDN": "923482665224",
        "MPOS": "1010@923355923388"
    }
    return safe_post(url, payload, headers)

def call_ubp_inquiry_api(x_hash):
    url = "https://rgw.8798-f464fa20.eu-de.ri1.apiconnect.appdomain.cloud/tmfb/dev-catalog/OTCUtilityBill/Inquiry"
    headers = {
        "X-Hash-Value": x_hash,
        "X-Channel": "retailergateway",
        "X-IBM-Client-Id": "924726a273f72a75733787680810c4e4",
        "X-IBM-Client-Secret": "7154c95b3351d88cb31302f297eb5a9c",
        "accept": "application/json",
        "content-type": "application/json"
    }
    payload = {
        "amount": "200",
        "ConsumerNumber": "06373430357100",
        "SenderMSISDN": "923115331606",
        "SenderCNIC": "6113362592217",
        "Company": "HESCO"
    }
    return safe_post(url, payload, headers)

def call_ubp_payment_api(x_hash, quote_id):
    url = "https://rgw.8798-f464fa20.eu-de.ri1.apiconnect.appdomain.cloud/tmfb/dev-catalog/OTCUtilityBill/Payment"
    headers = {
        "X-Hash-Value": x_hash,
        "X-Channel": "retailergateway",
        "X-IBM-Client-Id": "924726a273f72a75733787680810c4e4",
        "X-IBM-Client-Secret": "7154c95b3351d88cb31302f297eb5a9c",
        "accept": "application/json",
        "content-type": "application/json"
    }
    payload = {
        "Amount": "200",
        "ConsumerNumber": "06373430357100",
        "SenderMSISDN": "923115331606",
        "SenderCNIC": "6113362592217",
        "Company": "HESCO",
        "QuoteID": quote_id
    }
    return safe_post(url, payload, headers)

# ---------- Routes ----------
@app.route("/ret")
def index():
    return render_template("index.html")

@app.route("/run-apis")
def run_apis():
    results = {}

    # 1️⃣ LOGIN RESPONSE FIRST
    x_hash, login_data = call_login_api()
    results["login_response"] = login_data

    if not x_hash:
        results["error"] = "❌ Login failed. Stopping execution of other APIs."
        return jsonify(results)

    # 2️⃣ MATO IBFT INQUIRY + TRANSFER
    inquiry_result = call_mato_ibft_inquiry_api(x_hash)
    results["mato_ibft_inquiry"] = inquiry_result

    quote_id = None
    if isinstance(inquiry_result.get("response"), dict):
        quote_id = inquiry_result["response"].get("QuoteID") or inquiry_result["response"].get("quoteId")

    # If QuoteID missing, generate random one
    if not quote_id:
        quote_id = str(random.randint(1000, 9999))

    # Always call Transfer API
    results["mato_ibft_transfer"] = call_mato_ibft_transfer_api(x_hash, quote_id)

    # 3️⃣ CASH DEPOSIT
    results["cash_deposit_api"] = call_cash_deposit_api(x_hash)

    # 4️⃣ CASH WITHDRAWAL
    results["cash_withdrawal_api"] = call_cash_withdrawal_api(x_hash)

    # 5️⃣ UBP INQUIRY + PAYMENT
    ubp_inquiry_result = call_ubp_inquiry_api(x_hash)
    results["ubp_inquiry"] = ubp_inquiry_result

    ubp_quote_id = None
    if isinstance(ubp_inquiry_result.get("response"), dict):
        ubp_quote_id = ubp_inquiry_result["response"].get("QuoteID")

    if not ubp_quote_id:
        ubp_quote_id = str(random.randint(1000, 9999))

    results["ubp_payment"] = call_ubp_payment_api(x_hash, ubp_quote_id)

    return jsonify(results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=2000)
