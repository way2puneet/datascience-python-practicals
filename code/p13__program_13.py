# Dictionary methods
student = {"roll": 101, "name": "Riya", "course": "B.Sc. Data Science", "marks": 86}

# a) Print the dictionary items
print("Dictionary:", student)
print("\na) Items:")
for key, value in student.items():
    print(f"   {key:<7}: {value}")

# b) Access items by key
print("\nb) student['name']  =", student["name"])
print("   student['marks'] =", student["marks"])

# c) get() with a key that exists
print("\nc) student.get('course') =", student.get("course"))

# d) get() with a key that does not exist
print("d) student.get('phone')  =", student.get("phone"))
print("   student.get('phone', 'not given') =", student.get("phone", "not given"))

# e) len()
print("\ne) Number of items: len(student) =", len(student))

print("\nOther useful methods:")
print("keys()  :", list(student.keys()))
print("values():", list(student.values()))
student["marks"] = 90                 # change an item
student.update({"city": "Guntur"})    # add an item
print("After changing marks and adding city:", student)
print("pop('city') returned", student.pop("city"), "->", len(student), "items left")
