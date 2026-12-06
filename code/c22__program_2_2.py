import pandas as pd

sales = pd.read_csv("retail_sales_clean.csv")

# Q1. Which product category earns the most revenue?
revenue = sales.groupby("Product Category")["Total Amount"].sum()
print("Q1. Revenue by category (₹):")
print(revenue.sort_values(ascending=False))
print("Share of total revenue (%):")
print((revenue / revenue.sum() * 100).round(1))
print("Units sold and transactions by category:")
print(pd.DataFrame({"Units": sales.groupby("Product Category")["Quantity"].sum(),
                    "Deals": sales["Product Category"].value_counts()}))

# Q2. Which month recorded the highest sales?
monthly = sales.groupby("Month", sort=False)["Total Amount"].sum()
print("\nQ2. Revenue by month (₹):")
print(monthly)
print("Best month   :", monthly.idxmax(), "with ₹", monthly.max())
print("Weakest month:", monthly.idxmin(), "with ₹", monthly.min())

# Q3. How does the average spend differ by gender and by age group?
sales["Age Group"] = pd.cut(sales["Age"], bins=[17, 30, 45, 60],
                            labels=["18-30", "31-45", "46-60"])
print("\nQ3. Average spend by gender (₹):")
print(sales.groupby("Gender")["Total Amount"].mean().round(2))
print("Average spend by age group (₹):")
print(sales.groupby("Age Group", observed=True)["Total Amount"].mean().round(2))

# Q4. Who are the most valuable customers?
spend = sales.groupby("Customer ID")["Total Amount"].sum()
top = spend.sort_values(ascending=False).head(3)
print("\nQ4. Top three customers by total spend (₹):")
print(top)
visits = sales["Customer ID"].value_counts()
print("Customers with more than one visit:", (visits > 1).sum(),
      "of", sales["Customer ID"].nunique())
print("Share of top three in revenue:",
      round(top.sum() / spend.sum() * 100, 1), "%")
