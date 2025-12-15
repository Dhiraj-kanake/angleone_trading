import http.client
import json
import pandas as pd
from credentials.load_secrets import load_secrets
from stocksSymbolTokens.get_token import get_token


def get_historic_data(stock):
    conn = http.client.HTTPSConnection("apiconnect.angelone.in")
    secrets = load_secrets()
    payload = {
        "exchange": "NSE",
        "symboltoken": get_token(stock),
        "interval": "ONE_DAY",
        "fromdate": "2025-12-11 09:00",
        "todate": "2025-12-12 15:30"}
    payload_json_string = json.dumps(payload)
    headers = {
        'X-PrivateKey': secrets['api_keys']['private_key'],
        'Accept': 'application/json',
        'X-SourceID': 'WEB',
        'X-ClientLocalIP': secrets['ip_address']['ClientLocalIP'],
        'X-ClientPublicIP': secrets['ip_address']['ClientPublicIP'],
        'X-MACAddress': secrets['ip_address']['MACAddress'],
        'X-UserType': 'USER',
        'Authorization': secrets['Authorization']['bearer_token'],
        'Accept': 'application/json',
        'X-SourceID': 'WEB',
        'Content-Type': 'application/json'
    }
    conn.request("POST", "/rest/secure/angelbroking/historical/v1/getCandleData", payload_json_string.encode('utf-8'),
                 headers)
    res = conn.getresponse()
    raw_data = res.read()
    print(raw_data)
    decoded_data = raw_data.decode("utf-8")
    api_response = json.loads(decoded_data)
    candle_data = api_response.get('data', [])
    df = pd.DataFrame(candle_data)
    if not df.empty:
        df.columns = ['DateTime', 'Open', 'High', 'Low', 'Close', 'Volume']
        # Convert DateTime column to actual datetime objects for better handling
        df['DateTime'] = pd.to_datetime(df['DateTime'])

    print(f"DataFrame created successfully with shape: {df.shape}")
    print(df.head())

    # Save the DataFrame to a CSV file
    df.to_csv(f"minute/{stock}.csv", index=False)
    print("Data saved to stock_historic_data.csv")


if __name__ == '__main__':
    stock = "IDEA"
    get_historic_data(stock)
