import pandas as pd

def load_supermarket_data(path):
    """
    Loads supermarket sales data and parses date & time columns.
    """
    df = pd.read_csv(path)
    
    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"])
    
    return df
