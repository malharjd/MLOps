import pandas as pd
 
# Load the two CSV files
df1 = pd.read_csv('../data/billing_data.csv')
df2 = pd.read_csv('../data/customer_features.csv')
 
# Find matching rows based on a specific common column (e.g., 'ID')
matched_rows = pd.merge(df1, df2, on='CustomerID', how='inner')
 
# Save matched rows to a new CSV file
matched_rows.to_csv('matched_output.csv', index=False)
 
print("all row matched")
 
def check_csv_for_nulls(file_path):
    df = pd.read_csv(file_path)
    # 1. Quick true/false check
    has_nulls = df.isnull().values.any()
    print(f"\n--- Analysis for {file_path} ---")
    if has_nulls:
        print("❌ Found missing values!")
        # 2. Show count of nulls per column
        print("\nMissing values per column:")
        print(df.isnull().sum())
        # 3. Optional: Show the specific rows that have nulls
        null_rows = df[df.isnull().any(axis=1)]
        print("\nRows with missing data:")
        print(null_rows)
    else:
        print("✅ Clean! No missing values found.")
 
# Run the check on your files
check_csv_for_nulls('../data/billing_data.csv')
check_csv_for_nulls('../data/customer_features.csv')