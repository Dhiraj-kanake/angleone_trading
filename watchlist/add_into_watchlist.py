import requests
import json
from credentials.load_secrets import load_secrets  # Assuming your secrets loading works


def add_stock_to_watchlist(watchlist_name, stock_details):
    secrets = load_secrets()
    api_key = secrets['api_keys']['private_key']
    bearer_token = secrets['Authorization']['bearer_token']

    url = "https://apiconnect.angelone.in/v1/watchlist/scrip/add-and-delete"

    # The payload structure is critical
    payload = {
        "watchlistId": watchlist_name,
        "scripts_to_add": [stock_details],  # Pass a list of scripts to add
        "total_script": 1,
        "with_flag": True,
        "with_news": True,
        "with_section": True
    }

    headers = {
        'X-PrivateKey': api_key,
        'Accept': 'application/json',
        'X-SourceID': 'WEB',
        'X-ClientLocalIP': secrets['ip_address']['ClientLocalIP'],
        'X-ClientPublicIP': secrets['ip_address']['ClientPublicIP'],
        'X-MACAddress': secrets['ip_address']['MACAddress'],
        'Authorization': bearer_token,
        'Content-Type': 'application/json'
    }

    try:
        response = requests.put(url, data=json.dumps(payload), headers=headers)
        response.raise_for_status()  # Raise exception for 4xx/5xx errors

        response_data = response.json()
        print(f"API Response: {response_data}")

        if response_data.get('status') is True:
            print(f"Successfully added stock to watchlist '{watchlist_name}'")
        else:
            print(f"Failed to add stock: {response_data.get('message', 'Unknown error')}")

    except requests.exceptions.RequestException as e:
        print(f"A request error occurred: {e}")


if __name__ == '__main__':
    # Details for State Bank of India (SBIN) on NSE
    # You need the correct symboltoken for every stock you add.
    sbin_details = {
        "mktSegId": 1,
        "token": 25690
    }

    # Run the function
    add_stock_to_watchlist("17657850972", sbin_details)
