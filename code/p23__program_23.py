# Bar chart of revenue by product category (matplotlib)
import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("retail_sales_clean.csv")
revenue = (sales.groupby("Product Category")["Total Amount"].sum()
           .sort_values(ascending=False))
print("Revenue by product category (Rs):")
print(revenue)

fig, ax = plt.subplots(figsize=(7, 4.5))
bars = ax.bar(revenue.index, revenue.values, color=["navy", "steelblue", "lightsteelblue"],
              edgecolor="black")
ax.bar_label(bars, labels=[f"₹{v:,}" for v in revenue.values], padding=3)
ax.set_title("Revenue by Product Category, January to May 2026")
ax.set_xlabel("Product Category")
ax.set_ylabel("Revenue (₹)")
ax.set_ylim(0, revenue.max() * 1.15)
plt.tight_layout()
plt.savefig("bar_revenue.png", dpi=150)
plt.show()
