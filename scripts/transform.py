import pandas as pd

def transform():
    df = pd.read_csv("data/raw/customer_revenue.csv")

    df.columns = df.columns.str.lower().str.strip()
    df["revenue"] = df["revenue"].fillna(0)
    df["date"] = pd.to_datetime(df["date"])

    df_grouped = df.groupby(["customer_id", "region"])["revenue"].sum().reset_index()

    df_grouped.to_csv("data/processed/customer_revenue_clean.csv", index=False)
    print("Transformation complete")

if __name__ == "__main__":
    transform()