import pandas as pd
from src.data.config import DATA_PATH

def load_data():
    """Load the insurance dataset"""
    #file_path = r"C:\Users\ragin\OneDrive\Documents\insurance_project\src\data\insurance.csv"
    
    df = pd.read_csv(DATA_PATH)
    
    print("Data loaded successfully!")
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(df.head())
    
    return df


if __name__ == "__main__":
    load_data()