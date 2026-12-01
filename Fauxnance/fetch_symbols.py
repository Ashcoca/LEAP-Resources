import csv
import requests


url = "https://api.fauxnance.neueda.com/v1/symbols"
headers = {"X-Api-Key": "YOUR_API_KEY_HERE"}  # Replace with your key
params = {"market": "US", "limit": 200}

symbols = []

while True:
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    # 1. Stop gracefully if the API returns an empty body on a trailing cursor
    if not response.text.strip():
        print("Received empty response body; stopping pagination.")
        break

    # 2. Catch HTML/plain-text responses before crashing on .json()
    try:
        payload = response.json()
    except requests.exceptions.JSONDecodeError:
        print(f"Non-JSON response (Status {response.status_code}):")
        print(response.text[:300])
        break

    data = payload.get("data", {})
    symbols.extend(data.get("symbols", []))

    if data.get("cursor") is None:
        break

    params["cursor"] = data["cursor"]

# 3. Export to CSV (using symbols[0].keys() for the column headers)
if symbols:
    if isinstance(symbols[0], dict):
        fieldnames = symbols[0].keys()
        with open("symbols.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(symbols)
    else:
        # Fallback if the API returns a flat list of strings (e.g., ["AAPL", "MSFT"])
        with open("symbols.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["symbol"])
            for item in symbols:
                writer.writerow([item])

    print(f"Saved {len(symbols)} symbols to symbols.csv")
else:
    print("No symbols found to save.")
