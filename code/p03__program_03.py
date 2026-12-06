# Maximum of three numbers
a = float(input("Enter the first number : "))
b = float(input("Enter the second number: "))
c = float(input("Enter the third number : "))

if a >= b and a >= c:
    largest = a
elif b >= c:
    largest = b
else:
    largest = c

print("The maximum of", a, ",", b, "and", c, "is", largest)
print("Check with max():", max(a, b, c))
