# Pie chart of market share (matplotlib)
import matplotlib.pyplot as plt

companies = ["Company A", "Company B", "Company C", "Company D", "Company E", "Others"]
share = [28, 22, 18, 14, 10, 8]          # per cent of units sold (illustrative)

for name, s in zip(companies, share):
    print(f"{name:<10} {s:>3}%")
print("Total     ", sum(share), "%")
print("Market leader:", companies[share.index(max(share))])

explode = [0.08 if s == max(share) else 0 for s in share]
plt.figure(figsize=(6.5, 6.5))
plt.pie(share, labels=companies, autopct="%1.1f%%", startangle=90,
        counterclock=False, explode=explode, shadow=False,
        colors=plt.cm.Blues([0.7, 0.6, 0.5, 0.4, 0.3, 0.2]),
        wedgeprops={"edgecolor": "white"})
plt.title("Market Share of Smartphone Companies (illustrative)")
plt.axis("equal")
plt.savefig("pie_market_share.png", dpi=150)
plt.show()
