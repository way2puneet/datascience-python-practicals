# Check whether a number is a palindrome
number = int(input("Enter a number: "))

n = number
reverse = 0
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

print("Reverse of", number, "is", reverse)
if number == reverse:
    print(number, "is a palindrome")
else:
    print(number, "is not a palindrome")
