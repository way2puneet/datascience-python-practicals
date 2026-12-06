# List methods: append, extend, insert, pop, remove, clear
fruits = ["apple", "banana", "mango"]
print("Start           :", fruits)

fruits.append("orange")
print("append('orange'):", fruits)

fruits.extend(["grapes", "kiwi"])
print("extend([...])   :", fruits)

fruits.insert(1, "papaya")
print("insert(1, ...)  :", fruits)

last = fruits.pop()
print("pop()           :", fruits, "-> removed", repr(last))

second = fruits.pop(1)
print("pop(1)          :", fruits, "-> removed", repr(second))

fruits.remove("mango")
print("remove('mango') :", fruits)

fruits.clear()
print("clear()         :", fruits, " length", len(fruits))

print("\nappend() versus extend():")
a = [1, 2]; a.append([3, 4]); print("[1, 2].append([3, 4]) ->", a)
b = [1, 2]; b.extend([3, 4]); print("[1, 2].extend([3, 4]) ->", b)
