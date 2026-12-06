import pandas as pd

sales = pd.read_csv("retail_sales.csv")

# --- Inspection ---
print("Shape:", sales.shape)
print("Missing values:", sales.isnull().sum().sum())
print("Duplicate rows:", sales.duplicated().sum())
print("Categories:", sales["Product Category"].unique().tolist())

# --- Cleaning ---
sales = sales.drop_duplicates(ignore_index=True)        # 1. repeated row
sales["Product Category"] = (sales["Product Category"]
                             .str.strip().str.title())  # 2. label spacing and case
computed = sales["Quantity"] * sales["Price per Unit"]
sales["Total Amount"] = (sales["Total Amount"]
                         .fillna(computed).astype(int)) # 3. missing total
sales["Date"] = pd.to_datetime(sales["Date"],
                               format="%Y-%m-%d")       # 4. text to real dates
sales["Month"] = sales["Date"].dt.month_name()          # 5. derived column

print("\nAfter cleaning")
print("Shape:", sales.shape)
print("Missing values:", sales.isnull().sum().sum())
print("Duplicate rows:", sales.duplicated().sum())
print("Categories:", sales["Product Category"].unique().tolist())

print("\nThe two corrected rows:")
print(sales.loc[[7, 10], ["Transaction ID", "Product Category", "Total Amount"]])
print("\nFirst four rows with the derived Month column:")
print(sales[["Transaction ID", "Date", "Month", "Total Amount"]].head(4))

sales.to_csv("retail_sales_clean.csv", index=False)
