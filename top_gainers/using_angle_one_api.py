import http.client
import json
import pandas as pd
from credentials.load_secrets import load_secrets


def get_top_gainers():
    conn = http.client.HTTPSConnection("apiconnect.angelone.in")
    secrets = load_secrets()
    payload = {
        "datatype": "PercPriceGainers",
        "expirytype": "NEAR"
    }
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
    conn.request("POST", "/rest/secure/angelbroking/marketData/v1/topGainers", payload_json_string.encode('utf-8'),
                 headers)
    res = conn.getresponse()
    if res.status != 200:
        error_data = res.read().decode("utf-8")
        print(f"API Request Failed! Status Code: {res.status}")
        print(f"Error Response: {error_data}")
        return  # Exit function if API call fails
    raw_data = res.read()
    decoded_data = raw_data.decode("utf-8")
    api_response = json.loads(decoded_data)
    candle_data = api_response.get('data', [])
    if not isinstance(candle_data, list) or not candle_data:
        print(f"API response did not return expected data list.")
        print(f"Full API Response: {api_response}")
        return  # Exit function if data is bad
    print("candle_data", candle_data)
    df = pd.DataFrame(candle_data)
    if not df.empty:
        df.columns = ['tradingSymbol', 'percentChange', 'symbolToken', 'opnInterest', 'netChangeOpnInterest']
        # Convert DateTime column to actual datetime objects for better handling

    print(f"DataFrame created successfully with shape: {df.shape}")
    print(df.head())

    # Save the DataFrame to a CSV file
    df.to_csv(f"top_gainers_using_angleone.csv", index=False)
    print("Data saved to top_gainers_using_angleone.csv")


if __name__ == '__main__':
    stock = "FACT"
    get_top_gainers()
