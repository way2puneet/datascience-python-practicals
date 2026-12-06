import pandas as pd
import matplotlib.pyplot as plt

daily = pd.read_csv("abc_daily.csv", parse_dates=["Date"])
daily["MA20"] = daily["Close"].rolling(window=20).mean()

low = daily.loc[daily["Close"].idxmin()]
high = daily.loc[daily["Close"].idxmax()]
print("Trading days:", len(daily))
print("Lowest close : ₹", low["Close"], "on", low["Date"].date())
print("Highest close: ₹", high["Close"], "on", high["Date"].date())
print("Last close   : ₹", daily["Close"].iloc[-1])
print("Change from the base price of ₹412.50:",
      round((daily["Close"].iloc[-1] / 412.50 - 1) * 100, 1), "%")
print("The moving average starts on trading day",
      daily["MA20"].first_valid_index() + 1)

plt.figure(figsize=(9, 5))
plt.plot(daily["Date"], daily["Close"], color="silver", linewidth=1,
         label="Daily closing price")
plt.plot(daily["Date"], daily["MA20"], color="black", linewidth=2.2,
         label="20-day moving average")
plt.title("ABC Ltd. (fictional): Share Price, 2025-26")
plt.xlabel("Date")
plt.ylabel("Closing Price (₹)")
plt.grid(linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("fig_3_1.png", dpi=150)
plt.show()
