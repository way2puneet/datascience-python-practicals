# Histogram of customer ages (matplotlib)
import pandas as pd
import matplotlib.pyplot as plt

ages = pd.read_csv("customer_ages.csv")["Age"]
print("Customers:", len(ages))
print("Youngest:", ages.min(), " Oldest:", ages.max())
print("Mean age:", round(ages.mean(), 1), " Median age:", ages.median())

bins = list(range(15, 75, 5))            # 15-20, 20-25, ..., 65-70
groups = pd.cut(ages, bins=bins, right=False)
print("\nCustomers in each age band:")
print(groups.value_counts().sort_index().to_string())

plt.figure(figsize=(8, 4.5))
plt.hist(ages, bins=bins, color="steelblue", edgecolor="black")
plt.axvline(ages.mean(), color="red", linestyle="--",
            label=f"Mean = {ages.mean():.1f} years")
plt.title("Age Distribution of Customers")
plt.xlabel("Age (years)")
plt.ylabel("Number of Customers")
plt.xticks(bins)
plt.legend()
plt.tight_layout()
plt.savefig("hist_ages.png", dpi=150)
plt.show()
