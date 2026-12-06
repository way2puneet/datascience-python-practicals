# Check whether a number is prime
n = int(input("Enter a number: "))

if n < 2:
    print(n, "is not a prime number")
else:
    factor = None
    i = 2
    while i * i <= n:            # a factor, if any, is at most the square root of n
        if n % i == 0:
            factor = i
            break
        i = i + 1
    if factor is None:
        print(n, "is a prime number")
    else:
        print(n, "is not a prime number:", n, "=", factor, "x", n // factor)
