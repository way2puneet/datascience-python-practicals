# Cleaning a dirty dataset
import pandas as pd

df = pd.read_csv("customers_dirty.csv")
print("Original data:")
print(df)
print("Shape:", df.shape, " Empty cells:", df.isnull().sum().sum(),
      " Duplicate rows:", df.duplicated().sum())

# a) Remove rows that contain empty cells
df = df.dropna()
print("\na) After dropna():", df.shape[0], "rows")

# b) Clean wrong format: bring every date to one format
df["JoinDate"] = pd.to_datetime(df["JoinDate"], format="mixed")
print("b) JoinDate converted to dates:", pd.api.types.is_datetime64_any_dtype(df["JoinDate"]))

# c) Clean wrong data
print("c) Wrong values found:")
print(df.loc[(df["Age"] > 100) | (df["Spend"] < 0), ["CustomerID", "Age", "Spend"]])
df.loc[df["Age"] > 100, "Age"] = df["Age"] // 10     # 290 was typed for 29
df["Spend"] = df["Spend"].abs()                       # minus sign typed by mistake
df["Age"] = df["Age"].astype(int)

# d) Remove duplicates
print("d) Duplicate rows before:", df.duplicated().sum())
df = df.drop_duplicates(ignore_index=True)

print("\nCleaned data:")
print(df)
print("Shape:", df.shape, " Empty cells:", df.isnull().sum().sum(),
      " Duplicate rows:", df.duplicated().sum())
df.to_csv("customers_clean.csv", index=False)
