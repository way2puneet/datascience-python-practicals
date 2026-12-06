import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

daily = pd.read_csv("abc_daily.csv", parse_dates=["Date"])
monthly = pd.read_csv("abc_monthly.csv")

monthly["Return_Pct"] = monthly["Close"].pct_change() * 100
corr = monthly[["Close", "Revenue", "Expenses", "Profit", "Return_Pct"]].corr()
print("Correlation matrix of the monthly measures:")
print(corr.round(2))

daily["Return"] = daily["Close"].pct_change() * 100
daily.loc[0, "Return"] = (daily.loc[0, "Close"] / 412.50 - 1) * 100
# Financial year quarters: Apr-Jun = Q1, Jul-Sep = Q2, Oct-Dec = Q3, Jan-Mar = Q4
daily["Quarter"] = "Q" + ((daily["Date"].dt.month - 4) % 12 // 3 + 1).astype(str)

print("\nDaily returns by quarter (%):")
for q, r in daily.groupby("Quarter")["Return"]:
    q1, med, q3 = r.quantile([0.25, 0.5, 0.75])
    iqr = q3 - q1
    inside = r[(r >= q1 - 1.5 * iqr) & (r <= q3 + 1.5 * iqr)]
    outliers = len(r) - len(inside)
    print(f"{q}: median {med:5.2f}  box {q1:5.2f} to {q3:4.2f}  "
          f"whiskers {inside.min():5.2f} to {inside.max():4.2f}  outliers {outliers}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="Blues", vmin=0, vmax=1,
            linewidths=1, linecolor="white", ax=ax1)
ax1.set_title("Correlation of Monthly Measures")

sns.boxplot(data=daily, x="Quarter", y="Return", color="#b3c9ea",
            linecolor="black", ax=ax2)
ax2.axhline(0, color="black", linewidth=1)
ax2.set_title("Daily Returns by Quarter")
ax2.set_ylabel("Daily Return (%)")

plt.tight_layout()
plt.savefig("fig_3_4.png", dpi=150)
plt.show()
