# Basic data types in Python
age = 19                 # int: whole number
height = 5.6             # float: number with a decimal point
z = 3 + 4j               # complex: real part + imaginary part
name = "Riya"            # str: text
is_student = True        # bool: True or False
result = None            # NoneType: no value yet

print(f"{'Variable':<12}{'Value':<10}{'Type'}")
for label, value in [("age", age), ("height", height), ("z", z),
                     ("name", name), ("is_student", is_student), ("result", result)]:
    print(f"{label:<12}{str(value):<10}{type(value).__name__}")

print("\nWorking with the values:")
print("z.real =", z.real, " z.imag =", z.imag)
print("Next year age =", age + 1)
print("True + True =", True + True)        # bool is a kind of int

print("\nType conversion:")
print('int("25")   =', int("25"))
print("float(7)    =", float(7))
print("int(9.99)   =", int(9.99))           # drops the decimal part
print("str(3.5)    =", repr(str(3.5)))
print("bool(0)     =", bool(0), " bool('hi') =", bool("hi"))

print("\nCollection types:")
marks = [78, 85, 92]                       # list: ordered, changeable
point = (4, 7)                             # tuple: ordered, unchangeable
codes = {101, 102, 101, 103}              # set: unique items only
student = {"name": "Riya", "age": 19}      # dict: key-value pairs
for value in [marks, point, codes, student]:
    print(type(value).__name__, "->", value)
print("The repeated 101 is stored only once in the set.")
