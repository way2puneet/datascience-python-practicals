# Maximum of two numbers using a lambda function
maximum = lambda a, b: a if a > b else b

x = float(input("Enter the first number : "))
y = float(input("Enter the second number: "))
print("Maximum of", x, "and", y, "is", maximum(x, y))

# Lambdas are often passed to other functions
pairs = [(3, 9), (15, 4), (-2, -8)]
print("Maximum of each pair:", list(map(lambda p: maximum(p[0], p[1]), pairs)))
