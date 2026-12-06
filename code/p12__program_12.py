# Input n numbers, store them in a tuple, print the maximum and minimum
n = int(input("How many numbers? "))
items = []
for i in range(1, n + 1):
    items.append(int(input(f"Enter number {i}: ")))
numbers = tuple(items)

print("\nTuple   :", numbers)
print("Maximum :", max(numbers))
print("Minimum :", min(numbers))

# The same result without max() and min()
largest = smallest = numbers[0]
for x in numbers[1:]:
    if x > largest:
        largest = x
    if x < smallest:
        smallest = x
print("Found with a loop: maximum", largest, "and minimum", smallest)
