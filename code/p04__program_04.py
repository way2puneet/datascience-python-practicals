# Sum of the digits of a number
number = int(input("Enter a number: "))

n = abs(number)          # work with the number without its sign
total = 0
digits = []
while n > 0:
    digit = n % 10       # last digit
    total = total + digit
    digits.append(digit)
    n = n // 10          # remove the last digit

print("Digits taken from the right:", digits)
print("Sum of the digits of", number, "is", total)
