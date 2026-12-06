# Simple Interest and Compound Interest
principal = float(input("Enter the principal (Rs): "))
rate = float(input("Enter the rate of interest (% per year): "))
years = int(input("Enter the time (years): "))

simple = principal * rate * years / 100
amount = principal * (1 + rate / 100) ** years     # compounded once a year
compound = amount - principal

print(f"\nSimple Interest   = Rs {simple:,.2f}")
print(f"Compound Interest = Rs {compound:,.2f}")
print(f"Amount after {years} years: Rs {principal + simple:,.2f} (simple), "
      f"Rs {amount:,.2f} (compound)")
print(f"Compound interest earns Rs {compound - simple:,.2f} more")

print("\nYear   Simple (Rs)   Compound (Rs)")
for y in range(1, years + 1):
    si = principal * rate * y / 100
    ci = principal * (1 + rate / 100) ** y - principal
    print(f"{y:>4}   {si:>11,.2f}   {ci:>13,.2f}")
