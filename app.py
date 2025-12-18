import requests
from flask import Flask, request, jsonify
from datetime import datetime, timedelta
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("API_KEY")

SHEET_NAME = os.getenv("GOOGLE_SHEET_NAME")

# --- Google Sheets ---
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "credentials.json", scope
)
client = gspread.authorize(creds)
sheet = client.open(SHEET_NAME).sheet1


# --- Simple auth ---
def is_authorized(req):
    return (
        req.headers.get("X-API-KEY") == API_KEY
        or req.args.get("api_key") == API_KEY
    )


# --- NBU API ---
def fetch_rates(date_str):
    url = f"https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?date={date_str}&json"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


@app.route("/update", methods=["GET"])
def update_currency():
    if not is_authorized(request):
        return jsonify({"error": "Unauthorized"}), 401

    today = datetime.today().strftime("%Y-%m-%d")
    update_from = request.args.get("update_from", today)
    update_to = request.args.get("update_to", today)

    start_date = datetime.strptime(update_from, "%Y-%m-%d")
    end_date = datetime.strptime(update_to, "%Y-%m-%d")

    current_date = start_date
    rows_added = 0

    while current_date <= end_date:
        nbu_date = current_date.strftime("%Y%m%d")
        rates = fetch_rates(nbu_date)

        for r in rates:
            if r["cc"] in ("USD", "EUR"):
                sheet.append_row([
                    current_date.strftime("%Y-%m-%d"),
                    r["cc"],
                    r["rate"]
                ])
                rows_added += 1

        current_date += timedelta(days=1)

    return jsonify({
        "status": "success",
        "rows_added": rows_added,
        "period": f"{update_from} → {update_to}"
    })


if __name__ == "__main__":
    app.run(debug=True)
