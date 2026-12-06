# The math module
import math

print("math.pi         =", math.pi)
print("math.e          =", math.e)
print("sqrt(144)       =", math.sqrt(144))
print("pow(2, 10)      =", math.pow(2, 10))
print("factorial(6)    =", math.factorial(6))
print("gcd(48, 36)     =", math.gcd(48, 36))
print("ceil(4.2)       =", math.ceil(4.2))
print("floor(4.8)      =", math.floor(4.8))
print("trunc(-4.8)     =", math.trunc(-4.8))
print("fabs(-7.5)      =", math.fabs(-7.5))
print("log(100, 10)    =", math.log(100, 10))
print("log10(1000)     =", math.log10(1000))
print("log2(1024)      =", math.log2(1024))
print("exp(1)          =", math.exp(1))
print("radians(180)    =", math.radians(180))
print("degrees(pi / 2) =", math.degrees(math.pi / 2))
print("sin(30 deg)     =", round(math.sin(math.radians(30)), 4))
print("cos(60 deg)     =", round(math.cos(math.radians(60)), 4))
print("hypot(3, 4)     =", math.hypot(3, 4))
print("comb(5, 2)      =", math.comb(5, 2))

r = 7
print(f"\nArea of a circle of radius {r} = {math.pi * r ** 2:.2f}")
