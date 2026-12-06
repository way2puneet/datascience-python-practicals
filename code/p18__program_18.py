# The random module
import random

random.seed(10)        # fixes the sequence, so every run gives the same output

print("random()             :", round(random.random(), 4))
print("uniform(1, 10)       :", round(random.uniform(1, 10), 4))
print("randint(1, 6)        :", random.randint(1, 6))
print("randrange(0, 100, 5) :", random.randrange(0, 100, 5))

colours = ["red", "green", "blue", "yellow"]
print("choice(colours)      :", random.choice(colours))
print("sample(range(1, 50), 6):", random.sample(range(1, 50), 6))

cards = ["A", "K", "Q", "J", "10"]
random.shuffle(cards)
print("shuffle(cards)       :", cards)

rolls = [random.randint(1, 6) for _ in range(600)]
print("\nCounts of each face in 600 dice rolls:")
for face in range(1, 7):
    print(f"  {face}: {rolls.count(face)}")
