# NumPy array attributes: ndim, shape, size, dtype
import numpy as np

a = np.array([10, 20, 30, 40, 50])
b = np.array([[1.5, 2.0, 3.5],
              [4.0, 5.5, 6.0]])
c = np.zeros((2, 3, 4), dtype=int)
d = np.array(["Python", "R", "SQL"])

for label, arr in [("a", a), ("b", b), ("c", c), ("d", d)]:
    print(f"Array {label}: ndim={arr.ndim}  shape={arr.shape}  size={arr.size}  "
          f"dtype={arr.dtype}  itemsize={arr.itemsize}")

print("\nArray b:\n", b)
r = np.arange(12).reshape(3, 4)
print("\nnp.arange(12).reshape(3, 4):\n", r)
print("shape", r.shape, "-> rows", r.shape[0], "and columns", r.shape[1])
print("r.T.shape (transpose):", r.T.shape)
print("a.astype(float).dtype:", a.astype(float).dtype)
