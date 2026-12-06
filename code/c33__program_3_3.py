import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

monthly = pd.read_csv("abc_monthly.csv")
expenses = pd.read_csv("abc_expenses.csv")
labels = monthly["Month"].str[:3]                 # "Apr 2025" -> "Apr"

print("Months in which revenue exceeded expenses:",
      (monthly["Revenue"] > monthly["Expenses"]).sum(), "of", len(monthly))
print("Months with profit above ₹25 crore:",
      monthly.loc[monthly["Profit"] > 25, "Month"].tolist())
share = (expenses["Amount"] / expenses["Amount"].sum() * 100).round(1)
print("Raw materials share of expenses:", share[0], "%")
print("Employee benefits share       :", share[1], "%")
print("Together                      :", round(share[0] + share[1], 1), "%")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
x = np.arange(len(monthly))
ax1.bar(x - 0.2, monthly["Revenue"], width=0.4, color="navy", label="Revenue")
ax1.bar(x + 0.2, monthly["Expenses"], width=0.4, color="#eeeeee",
        edgecolor="black", hatch="//", label="Expenses")
ax1.set_xticks(x)
ax1.set_xticklabels(labels)
ax1.set_title("Monthly Revenue and Expenses (₹ crore)")
ax1.legend(loc="upper left", ncol=2)

greys = ["#666666", "#999999", "#bbbbbb", "#d4d4d4", "#e6e6e6", "#ffffff"]
ax2.pie(expenses["Amount"], labels=expenses["Head"], autopct="%1.1f%%",
        startangle=90, counterclock=False, colors=greys, pctdistance=0.72,
        wedgeprops={"edgecolor": "black"})
ax2.set_title("Expense Heads for 2025-26")

plt.tight_layout()
plt.savefig("fig_3_2.png", dpi=150)
plt.show()
