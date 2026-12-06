# Factorial of a number using recursion
def fact(n):
    if n <= 1:              # base case: 0! = 1! = 1
        return 1
    return n * fact(n - 1)  # recursive case

num = int(input("Enter a number: "))
if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("How the calls unfold:")
    for k in range(num, 1, -1):
        print(f"   fact({k}) = {k} x fact({k - 1})")
    print("   fact(1) = 1   (base case)")
    print(f"{num}! = {fact(num)}")
