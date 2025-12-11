from flask import Flask, render_template, send_from_directory
import requests
from datetime import datetime
import csv
import os

app = Flask(__name__)

# Coins and currencies you want to track
COINS = ["bitcoin", "ethereum", "solana", "cardano", "dogecoin"]
VS_CURRENCIES = ["usd", "inr"]


def get_crypto_data():
    """
    Fetch live crypto prices from CoinGecko API.
    """
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": ",".join(COINS),
        "vs_currencies": ",".join(VS_CURRENCIES),
        "include_24hr_change": "true",
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    result = []
    for coin in COINS:
        info = data.get(coin, {})
        result.append(
            {
                "name": coin.capitalize(),
                "symbol": coin[:3].upper(),
                "prices": {cur.upper(): info.get(cur) for cur in VS_CURRENCIES},
                "changes": {
                    cur.upper(): info.get(f"{cur}_24h_change")
                    for cur in VS_CURRENCIES
                },
            }
        )
    return result


def get_csv_path():
    """
    Return (csv_full_path, data_folder_path).
    Ensures the data folder exists.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    csv_path = os.path.join(data_dir, "crypto_prices.csv")
    return csv_path, data_dir


def save_to_csv(crypto_data):
    """
    Save crypto prices safely in CSV file.
    """
    filename, _ = get_csv_path()
    file_exists = os.path.isfile(filename)

    try:
        with open(filename, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Write header once
            if not file_exists:
                header = ["Time", "Coin"]
                for cur in VS_CURRENCIES:
                    cur_u = cur.upper()
                    header += [f"Price({cur_u})", f"24h Change({cur_u})"]
                writer.writerow(header)

            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            for coin in crypto_data:
                row = [now, coin["name"]]
                for cur in VS_CURRENCIES:
                    key = cur.upper()
                    row.append(coin["prices"].get(key))
                    row.append(coin["changes"].get(key))
                writer.writerow(row)

    except PermissionError:
        # Don’t crash the app if Excel is locking the file
        print("⚠ CSV file is open in another program. Close it to allow writing.")


@app.route("/")
def dashboard():
    cryptos = get_crypto_data()
    save_to_csv(cryptos)
    last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    labels = [x["name"] for x in cryptos]
    prices_usd = [x["prices"].get("USD", 0) for x in cryptos]

    return render_template(
        "dashboard.html",
        cryptos=cryptos,
        last_updated=last_updated,
        vs_currencies=[c.upper() for c in VS_CURRENCIES],
        graph_labels=labels,
        graph_data=prices_usd,
    )


@app.route("/download")
def download_csv():
    """
    Let the user download the crypto_prices.csv file.
    """
    csv_path, data_dir = get_csv_path()

    if not os.path.exists(csv_path):
        # File not created yet
        return "CSV file not generated yet. Open the dashboard once to create it.", 404

    # send_from_directory(directory, filename, ...)
    return send_from_directory(
        data_dir,
        "crypto_prices.csv",
        as_attachment=True,
        mimetype="text/csv"
    )


if __name__ == "__main__":
    app.run(debug=True)
