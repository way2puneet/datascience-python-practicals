# Factorial of a number using a function
def factorial(n):
    """Return n! = 1 x 2 x ... x n."""
    result = 1
    for i in range(2, n + 1):
        result = result * i
    return result

num = int(input("Enter a number: "))
if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    print(f"{num}! = {factorial(num)}")
    print("Factorials from 0 to", num, ":", [factorial(k) for k in range(num + 1)])
