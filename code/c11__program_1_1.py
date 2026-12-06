import pandas as pd

# Table 1.1 in short form: operation, data produced, category of data
data = [
    ("Account opening",  "Customer records",           "Structured"),
    ("Transfers",        "Transaction records",        "Structured"),
    ("Loans",            "Loan accounts",              "Structured"),
    ("Cheque clearing",  "Scanned cheque images",      "Unstructured"),
    ("KYC verification", "Scanned identity documents", "Unstructured"),
    ("Customer care",    "Call recordings",            "Unstructured"),
    ("Grievances",       "Complaint emails",           "Unstructured"),
    ("Mobile banking",   "JSON API responses",         "Semi-structured"),
    ("Statements",       "XML statements",             "Semi-structured"),
    ("Liquidity",        "Daily closing balances",     "Time series"),
    ("ATM network",      "Hourly withdrawals",         "Time series"),
    ("Investments",      "Daily share prices and NAVs", "Time series"),
]
bank = pd.DataFrame(data, columns=["Operation", "Data Produced", "Category"])

print("Kinds of data held by the bank, by category:")
print(bank["Category"].value_counts())
print("\nOperations that produce unstructured data:")
print(bank.loc[bank["Category"] == "Unstructured", "Operation"].tolist())

# Fraud detection: compare a new card payment with the customer's past payments
past = pd.Series([1500, 2600, 900, 3400, 1800, 2200, 1200, 2900, 1700, 1800])
usual_city, usual_hours = "Guntur", range(9, 21)    # daytime, 9 a.m. to 8 p.m.
amount, city, hour = 48000, "Chennai", 2            # the new payment, at 2 a.m.

z = (amount - past.mean()) / past.std()
print("\nAverage past payment (₹):", past.mean())
print("Standard deviation (₹):", round(past.std(), 2))
print("z-score of the new payment:", round(z, 1))

reasons = []
if z > 3:
    reasons.append("amount far above usual spending")
if city != usual_city:
    reasons.append("unusual location")
if hour not in usual_hours:
    reasons.append("unusual time of day")

if reasons:
    print("Decision: HOLD the payment and ask the customer to confirm")
    print("Reasons:", ", ".join(reasons))
else:
    print("Decision: allow the payment")
