import pandas as pd
import requests
import io
import os


def fetch_and_save_instrument_master(output_filename="stockTokenMap.csv"):
    """
    Downloads the instrument master JSON file from the SmartAPI link,
    filters for NSE Equity stocks, and saves the results to a CSV file.
    """
    # The official URL provided by Angel One for the script master
    url = 'https://margincalculator.angelbroking.com/OpenAPI_File/files/OpenAPIScripMaster.json'

    print(f"Downloading instrument master from: {url}")

    try:
        # Fetch the data from the URL
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes

        # Read the JSON content directly into a pandas DataFrame
        instrument_df = pd.DataFrame(response.json())

        # Filter for relevant stocks (e.g., National Stock Exchange (NSE) Equity segment)
        # We look for 'NSE' in 'exch_seg' and typically '-EQ' in the 'symbol' for standard equities
        # Note: Some symbols like JIOFIN don't have -EQ, so filtering only by 'NSE' segment is safer for all listings
        nse_equity_df = instrument_df[
            (instrument_df['exch_seg'] == 'NSE') & (instrument_df['instrumenttype'] == "") & (instrument_df[
                                                                                                  'symbol'].str.endswith(
                'EQ'))
            # Filter out options/futures/etc.
            ].copy()  # Use copy to avoid potential SettingWithCopyWarning

        # Select only the relevant columns we need for tracking
        final_columns = ['name', 'token', 'exch_seg', 'symbol']
        print("nse_equity_df.columns: ", nse_equity_df.columns)
        # Ensure all columns exist before selecting
        final_columns = [col for col in final_columns if col in nse_equity_df.columns]

        nse_equity_df = nse_equity_df[final_columns]

        # Save the filtered data to a CSV file
        nse_equity_df.to_csv(output_filename, index=False)

        print(f"\nSuccessfully saved {len(nse_equity_df)} NSE equity instruments to '{output_filename}'.")
        print("Columns saved:", nse_equity_df.columns.tolist())

    except requests.exceptions.RequestException as e:
        print(f"An error occurred during the web request: {e}")
    except ValueError as e:
        print(f"Error decoding JSON response: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    fetch_and_save_instrument_master()
