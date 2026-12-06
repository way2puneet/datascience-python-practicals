# Correlation heatmap (seaborn)
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

iris = pd.read_csv("iris.csv")
corr = iris.drop(columns="species").corr()
print("Correlation matrix of the iris measurements:")
print(corr.round(2))

pairs = corr.where(~(corr == 1)).stack()
print("\nStrongest relationship:", pairs.idxmax(), round(pairs.max(), 2))
print("Weakest relationship  :", pairs.abs().idxmin(), round(pairs.loc[pairs.abs().idxmin()], 2))

plt.figure(figsize=(7, 5.5))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1,
            linewidths=0.5, square=True)
plt.title("Correlation Heatmap of Iris Measurements")
plt.tight_layout()
plt.savefig("heatmap_iris.png", dpi=150)
plt.show()
