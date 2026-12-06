# String slicing: text[start:stop:step]
text = "DataScience"
print("Text:", text, " Length:", len(text))
print("Index   :", " ".join(f"{i:>2}" for i in range(len(text))))
print("Letter  :", " ".join(f"{c:>2}" for c in text))
print("Negative:", " ".join(f"{i:>2}" for i in range(-len(text), 0)))

print("\ntext[0]      =", text[0])
print("text[-1]     =", text[-1])
print("text[0:4]    =", text[0:4])
print("text[4:]     =", text[4:])
print("text[:4]     =", text[:4])
print("text[4:8]    =", text[4:8])
print("text[-7:]    =", text[-7:])
print("text[-7:-3]  =", text[-7:-3])
print("text[::2]    =", text[::2])
print("text[1::2]   =", text[1::2])
print("text[::-1]   =", text[::-1])
print("text[20:30]  =", repr(text[20:30]))

word = "level"
print("\nIs", repr(word), "a palindrome?", word == word[::-1])
email = "riya.sharma@college.edu"
at = email.find("@")
print("User name:", email[:at], " Domain:", email[at + 1:])
