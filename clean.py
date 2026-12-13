from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "messy_sales.csv"
OUTPUT_FILE = BASE_DIR / "cleaned_sales.csv"


def clean_sales_data(input_file: Path) -> pd.DataFrame:
    df = pd.read_csv(input_file)

    print("Before:", df.shape)
    print("Missing values:\n", df.isna().sum())
    print("Duplicates:", df.duplicated().sum())

    df = df.drop_duplicates()

    for column in ["Customer Name", "City", "Product"]:
        df[column] = df[column].astype("string").str.strip().str.title()

    df["Customer Name"] = df["Customer Name"].fillna("Unknown")
    df["City"] = df["City"].fillna("Unknown")

    df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
    df["Quantity"] = df["Quantity"].astype(int)

    df["Price"] = df["Price"].fillna(
        df.groupby("Product", dropna=False)["Price"].transform("median")
    )

    iso_dates = pd.to_datetime(
        df["Order Date"], format="%Y-%m-%d", errors="coerce"
    )
    dmy_dates = pd.to_datetime(
        df["Order Date"], format="%d/%m/%Y", errors="coerce"
    )
    df["Order Date"] = iso_dates.fillna(dmy_dates)

    df["Total"] = df["Quantity"] * df["Price"]

    print("After:", df.shape)
    print("Missing values:\n", df.isna().sum())
    return df


if __name__ == "__main__":
    cleaned_df = clean_sales_data(INPUT_FILE)
    cleaned_df.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved cleaned data to: {OUTPUT_FILE}")
    print(cleaned_df.to_string(index=False))
