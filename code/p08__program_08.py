# Strings and string methods
text = "  data science using Python  "
print("Original      :", repr(text))
s = text.strip()
print("strip()       :", repr(s))
print("upper()       :", s.upper())
print("lower()       :", s.lower())
print("title()       :", s.title())
print("capitalize()  :", s.capitalize())
print("len()         :", len(s))
print("count('n')    :", s.count("n"))
print("find('using') :", s.find("using"))
print("find('java')  :", s.find("java"))
print("replace()     :", s.replace("Python", "Pandas"))
print("startswith()  :", s.startswith("data"))
print("endswith()    :", s.endswith("python"))

words = s.split()
print("split()       :", words)
print("'-'.join()    :", "-".join(words))

print("\nOperators on strings:")
first, last = "Data", "Science"
print("Concatenation :", first + " " + last)
print("Repetition    :", "ab" * 3)
print("Membership    :", "Sci" in last)

print("\nChecking the kind of characters:")
for item in ["2026", "Python", "Python3", "   "]:
    print(f"{item!r:10} isdigit={item.isdigit()!s:5} isalpha={item.isalpha()!s:5} "
          f"isalnum={item.isalnum()!s:5} isspace={item.isspace()}")
