import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

daily = pd.read_csv("abc_daily.csv", parse_dates=["Date"])
monthly = pd.read_csv("abc_monthly.csv")

# Daily return in per cent; the first day is measured from the base price ₹412.50
daily["Return"] = daily["Close"].pct_change() * 100
daily.loc[0, "Return"] = (daily.loc[0, "Close"] / 412.50 - 1) * 100
ret = daily["Return"]

print(f"Average daily return: {ret.mean():.2f} %")
print(f"Standard deviation  : {ret.std():.2f} %")
print("Largest fall:", round(ret.min(), 1), "%   Largest rise:", round(ret.max(), 1), "%")
print("Days with a move of more than 3%:", (ret.abs() > 3).sum())

counts, edges = np.histogram(ret, bins=20)
k = counts.argmax()
print("Tallest bar:", counts[k], "days, from", round(edges[k], 2),
      "% to", round(edges[k + 1], 2), "%")
print("Correlation of revenue and profit:",
      round(monthly["Revenue"].corr(monthly["Profit"]), 2))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.5))
ax1.hist(ret, bins=20, color="lightgrey", edgecolor="black")
ax1.axvline(ret.mean(), color="black", linestyle="--", label="Mean")
ax1.set_title("Daily Returns")
ax1.set_xlabel("Daily Return (%)")
ax1.set_ylabel("Number of Days")
ax1.legend()

ax2.scatter(monthly["Revenue"], monthly["Profit"], color="navy",
            edgecolor="black", s=60)
ax2.set_title("Revenue and Profit by Month")
ax2.set_xlabel("Revenue (₹ crore)")
ax2.set_ylabel("Profit (₹ crore)")

plt.tight_layout()
plt.savefig("fig_3_3.png", dpi=150)
plt.show()
