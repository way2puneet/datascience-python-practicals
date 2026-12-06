# NumPy statistical operations
import numpy as np

# Marks of five students (rows) in three subjects (columns)
marks = np.array([[78, 85, 62],
                  [90, 72, 88],
                  [56, 64, 70],
                  [84, 91, 79],
                  [69, 58, 95]])
subjects = ["Python", "Statistics", "Maths"]
print("Marks:\n", marks)

print("\nWhole array")
print("sum    :", marks.sum())
print("mean   :", marks.mean())
print("median :", np.median(marks))
print("std    :", round(marks.std(), 2))
print("var    :", round(marks.var(), 2))
print("min/max:", marks.min(), "/", marks.max())
print("75th percentile:", np.percentile(marks, 75))

print("\nPer subject (axis=0)")
for name, avg, top in zip(subjects, marks.mean(axis=0), marks.max(axis=0)):
    print(f"{name:<11} mean {avg:5.1f}   max {top}")
print("top student (row) in each subject:", marks.argmax(axis=0))

print("\nPer student (axis=1)")
print("total  :", marks.sum(axis=1))
print("average:", marks.mean(axis=1).round(2))
print("Best student is row", marks.sum(axis=1).argmax())
print("Correlation of Python and Statistics marks:",
      round(np.corrcoef(marks[:, 0], marks[:, 1])[0, 1], 2))
