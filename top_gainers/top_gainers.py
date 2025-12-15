import yfinance as yf
import pandas as pd
import datetime


def get_close_value(ticker_symbol):
    try:
        data = yf.download(ticker_symbol, period="1d", interval="1d", auto_adjust=True, progress=False, threads=True)
        if not data.empty:
            # print("data['Close'].iloc[-1]: ", data['Close'].iloc[-1][-1])
            result = data['Close'].iloc[-1, -1]
            return result
        else:
            print(f"close value not found for: {ticker_symbol}")
            return 0
    except Exception as e:
        print(f"An error occurred: {e}")


def get_market_caps(ticker_list):
    """
    Fetches and displays the current market capitalization for a list of tickers.
    """
    all_stock_data = []
    count = 0
    for ticker_symbol in ticker_list:
        count += 1
        print("count:", count, "ticker:  ", ticker_symbol)
        try:
            stock = yf.Ticker(ticker_symbol)

            # The .info dictionary contains comprehensive financial information
            market_cap = stock.info.get('marketCap', 0)  # Use 0 as default if not found
            Open = stock.info.get('open', 0)
            close = get_close_value(ticker_symbol)  # Your custom function
            if not close:
                continue
            volume = stock.info.get('volume', 0)
            previous_close = stock.info.get('previousClose', 0.0)
            change = ((close - previous_close) / previous_close) * 100 if previous_close else 0

            # Create a single dictionary (row) for the current stock
            stock_data = {
                'Ticker': ticker_symbol,
                'Date': (datetime.datetime.today()).strftime("%d-%m-%Y"),
                'Open': Open,
                'Close': round(close, 2),
                'previous_close': round(previous_close, 2),
                # 'Market Cap': f"{market_cap / 10000000:,.2f}Cr",
                'Market Cap': market_cap,
                'Volume': volume,
                'Change': round(change, 2)
            }

            # Append the row to the list of all data
            all_stock_data.append(stock_data)

        except Exception as e:
            # all_stock_data[ticker_symbol] = f"Error fetching data: {e}"
            print(f"Error fetching data: {e}")

    # Display results using pandas for better readability
    df = pd.DataFrame(all_stock_data).sort_values(by='Change',
                                                  ascending=False)  # [:100].sort_values(by='Volume', ascending=False)

    df_updated = pd.DataFrame()
    data1 = df[:10].sort_values(by="Volume", ascending=False)
    data2 = df[10:20].sort_values(by="Volume", ascending=False)
    data3 = df[20:30].sort_values(by="Volume", ascending=False)
    df_updated = pd.concat([df_updated, data1[0:4], data2[0:4], data3[0:4]], ignore_index=True)
    df_updated.to_csv("filtered_stocks.csv")


# Example for NVIDIA (NVDA) and State Bank of India (SBIN.NS)
if __name__ == '__main__':
    data = pd.read_csv("../stock_list/NSE/nse_stock_list.csv")
    tickers_to_check = data['0'].tolist()

    # for index, val in enumerate(tickers_to_check):
    #     tickers_to_check[index] = val + ".NS"

    # manual_list = ['IRCTC.NS', 'NFL.NS', 'SBIN.NS', 'TCS.NS', 'DBREALTY.NS', 'ORIENTCEM.NS','KALYANI.NS']

    get_market_caps(tickers_to_check)
    # get_market_caps(manual_list)
