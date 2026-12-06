# Arithmetic operators
a = 17
b = 5
print("a =", a, " b =", b)
print("Addition        a + b  =", a + b)
print("Subtraction     a - b  =", a - b)
print("Multiplication  a * b  =", a * b)
print("Division        a / b  =", a / b)
print("Floor division  a // b =", a // b)
print("Modulus         a % b  =", a % b)
print("Exponent        a ** b =", a ** b)

print("\nCheck: (a // b) * b + a % b =", (a // b) * b + a % b)
print("Floor division with a negative number: -17 // 5 =", -17 // 5)
print("Remainder with a negative number:      -17 % 5  =", -17 % 5)
print("Precedence: 2 + 3 * 4 ** 2 =", 2 + 3 * 4 ** 2)
print("Brackets:  (2 + 3) * 4 ** 2 =", (2 + 3) * 4 ** 2)

x = 10
x += 5      # same as x = x + 5
x *= 2      # same as x = x * 2
print("\nAugmented assignment: x = 10; x += 5; x *= 2 gives x =", x)
