import pandas as pd

monthly = pd.read_csv("abc_monthly.csv")
expenses = pd.read_csv("abc_expenses.csv")

# Profit should equal revenue minus expenses in every month
check = (monthly["Revenue"] - monthly["Expenses"]).round(1)
print("Profit = Revenue - Expenses in every month:", (check == monthly["Profit"]).all())

monthly["Margin"] = (monthly["Profit"] / monthly["Revenue"] * 100).round(1)
monthly["Return_Pct"] = (monthly["Close"].pct_change() * 100).round(2)
print(monthly[["Month", "Close", "Profit", "Margin", "Return_Pct"]].to_string(index=False))

best = monthly.loc[monthly["Margin"].idxmax()]
print("\nHighest margin:", best["Month"], "with", best["Margin"], "%")

rev, exp, prof = monthly[["Revenue", "Expenses", "Profit"]].sum().round(1)
print("Year totals (₹ crore): revenue", rev, "| expenses", exp, "| profit", prof)
print("Margin for the year:", round(prof / rev * 100, 1), "%")

expenses["Share_Pct"] = (expenses["Amount"] / expenses["Amount"].sum() * 100).round(1)
print("\nExpense heads (₹ crore and share of total):")
print(expenses.to_string(index=False))
print("Total of the expense heads:", round(expenses["Amount"].sum(), 1))
