import pandas as pd

def extract():
    df = pd.read_csv("data/raw/customer_revenue.csv")
    print("Extraction complete")
    return df

if __name__ == "__main__":
    df = extract()
    print(df.head())