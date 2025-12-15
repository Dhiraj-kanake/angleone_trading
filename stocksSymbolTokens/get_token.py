import pandas as pd
import os


def load_token_map(filename="stockTokenMap.csv"):
    # 1. Get the directory where the current Python script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # 2. Construct the full, absolute path to the CSV file
    full_path = os.path.join(script_dir, filename)

    # 3. Read the CSV using the guaranteed correct path
    try:
        token_map = pd.read_csv(full_path, index_col='name')
        print(f"Successfully loaded file from: {full_path}")
        return token_map
    except FileNotFoundError:
        print(f"Error: File not found at the expected location: {full_path}")
        raise  # Re-raise the error or handle it gracefully


def get_token(name):
    token_map = load_token_map()
    stock_token = token_map.loc[name, 'token']
    if stock_token:
        return str(stock_token)
    else:
        print(f"{name} not found")
        return None
