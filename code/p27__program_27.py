# Boxplot (seaborn)
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

iris = pd.read_csv("iris.csv")
print("Petal length (cm) by species:")
summary = iris.groupby("species")["petal_length"].describe()
print(summary[["min", "25%", "50%", "75%", "max"]])

print("\nOutliers (beyond 1.5 x IQR from the box):")
for species, values in iris.groupby("species")["petal_length"]:
    q1, q3 = values.quantile([0.25, 0.75])
    iqr = q3 - q1
    out = values[(values < q1 - 1.5 * iqr) | (values > q3 + 1.5 * iqr)]
    print(f"  {species:<16} {sorted(out.tolist())}")

plt.figure(figsize=(7, 5))
sns.boxplot(data=iris, x="species", y="petal_length", hue="species",
            palette="Set2", legend=False)
plt.title("Petal Length of the Three Iris Species")
plt.xlabel("Species")
plt.ylabel("Petal length (cm)")
plt.tight_layout()
plt.savefig("boxplot_iris.png", dpi=150)
plt.show()
