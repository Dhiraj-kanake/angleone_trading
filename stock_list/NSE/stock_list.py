import requests
import pandas as pd
import io


def get_nse_stock_list():
    """
    Downloads the complete list of all listed equities from the NSE website
    and returns a list of ticker symbols.
    """
    # URL for the official NSE list of all listed equities (requires user-agent header)
    nse_url = "https://nsearchives.nseindia.com/content/equities/EQUITY_L.csv"

    # Required headers to mimic a web browser request and avoid being blocked by NSE
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36'}

    try:
        # Use a session to handle potential cookie/session requirements
        s = requests.Session()
        s.headers.update(headers)
        response = s.get(nse_url, timeout=10)
        s.close()

        # Check if the request was successful
        if response.status_code == 200:
            # Read the CSV content into a pandas DataFrame
            df = pd.read_csv(io.BytesIO(response.content))

            # The column with stock symbols is typically named 'SYMBOL'
            stock_symbols = df['SYMBOL'].tolist()
            return stock_symbols
        else:
            print(f"Failed to fetch data: Status code {response.status_code}")
            return []

    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the web request: {e}")
        return []


# --- Example Usage ---
all_nse_tickers = get_nse_stock_list()
for index, val in enumerate(all_nse_tickers):
    all_nse_tickers[index] = val + ".NS"

if all_nse_tickers:
    print(f"Successfully retrieved {len(all_nse_tickers)} stock symbols.")
    data = pd.DataFrame(all_nse_tickers)
    data.to_csv(f"nse_stock_list.csv")
    print(f"\nData saved to nse_stock_list.csv")
else:
    print(f"No historical data found")
    # You can now use this list for analysis or with yfinance
    # For yfinance, remember to append ".NS" suffix to each symbol.
