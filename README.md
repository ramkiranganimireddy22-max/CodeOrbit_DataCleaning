# Task 1: Data Cleaning using Python (pandas)

## Dataset
A small sample sales dataset created for practice (12 rows, 7 columns) with missing values, duplicates and formatting issues.

## Cleaning steps
1. Loaded the CSV and checked missing values and duplicates.
2. Removed 2 duplicate rows (12 -> 10).
3. Trimmed extra spaces and applied Title Case to Customer Name, City and Product.
4. Filled missing Customer Name and City with "Unknown".
5. Filled missing Quantity with the median quantity.
6. Filled missing Price with the median price of the same product.
7. Converted two date formats (YYYY-MM-DD and DD/MM/YYYY) into one. The 1 missing date was left blank.
8. Added a Total column (Quantity x Price).
9. Saved the result as cleaned_sales.csv.

## How to run
    pip install pandas
    python clean.py
