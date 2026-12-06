# Built-in functions on a list: len, max, min, sorted
marks = [72, 88, 45, 91, 66, 88, 57]
print("Marks       :", marks)
print("len(marks)  :", len(marks))
print("max(marks)  :", max(marks))
print("min(marks)  :", min(marks))
print("sorted(marks)               :", sorted(marks))
print("sorted(marks, reverse=True) :", sorted(marks, reverse=True))
print("Original list after sorted():", marks)

print("\nAverage mark:", round(sum(marks) / len(marks), 2))
print("Range       :", max(marks) - min(marks))

names = ["Ravi", "anu", "Kiran", "Bala"]
print("\nNames               :", names)
print("sorted(names)       :", sorted(names))
print("sorted, ignore case :", sorted(names, key=str.lower))
print("Longest name        :", max(names, key=len))
