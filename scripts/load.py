import pandas as pd
import sqlite3

def load():
    df = pd.read_csv("data/processed/customer_revenue_clean.csv")
    conn = sqlite3.connect("customer_revenue.db")
    df.to_sql("customer_revenue", conn, if_exists="replace", index=False)
    conn.close()
    print("Load complete")

if __name__ == "__main__":
    load()