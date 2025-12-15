import requests
import json
import pandas as pd
from credentials.load_secrets import load_secrets  # Assuming your secrets loading works


def get_top_gainers_smartapi():
    # 1. Load credentials
    secrets = load_secrets()
    api_key = secrets['api_keys']['private_key']
    bearer_token = secrets['Authorization']['bearer_token']

    # 2. Define API endpoint and payload
    url = "https://apiconnect.angelone.in/rest/secure/angelbroking/marketData/v1/gainersLosers"
    payload = {
        "datatype": "PercOIGainers",  # Or "PercOILosers" for top losers
        "expirytype": "NEAR"  # Options: "NEAR", "NEXT", "FAR"
    }

    # 3. Define headers
    headers = {
        'X-PrivateKey': api_key,
        'Accept': 'application/json',
        'X-SourceID': 'WEB',
        'X-ClientLocalIP': secrets['ip_address']['ClientLocalIP'],
        'X-ClientPublicIP': secrets['ip_address']['ClientPublicIP'],
        'X-MACAddress': secrets['ip_address']['MACAddress'],
        'Authorization': secrets['Authorization']['bearer_token'],
        'Content-Type': 'application/json'
    }

    # 4. Make the POST request
    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        api_response = response.json()

        # 5. Process the response data
        # Check the status field in the JSON response
        if api_response.get('status') is True and 'data' in api_response:
            candle_data = api_response['data']
            if candle_data:
                df = pd.DataFrame(candle_data)
                # Ensure the number of columns matches the rename list
                if df.shape[1] == 5:
                    df.columns = ['tradingSymbol', 'percentChange', 'symbolToken', 'opnInterest',
                                  'netChangeOpnInterest']
                    print(f"DataFrame created successfully with shape: {df.shape}")
                    print(df.head())
                    df.to_csv(f"top_gainers_using_smartapi.csv", index=False)
                    print("Data saved to top_gainers_using_smartapi.csv")
                else:
                    print(f"Unexpected number of columns returned: {df.shape[1]}")
                    print(df.head())
            else:
                print("API returned an empty list for top gainers data.")
        else:
            print(f"API Error Response: {api_response.get('message', 'Unknown error')}")
            print(f"Full Response: {api_response}")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        print(f"Response body: {response.text}")
    except requests.exceptions.RequestException as req_err:
        print(f"A general request error occurred: {req_err}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == '__main__':
    get_top_gainers_smartapi()
