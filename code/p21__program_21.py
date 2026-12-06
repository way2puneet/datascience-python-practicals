# Reading data from different sources into a pandas DataFrame
import pandas as pd

# a) Excel file
marks = pd.read_excel("students.xlsx", sheet_name="Marks")
print("a) Data read from students.xlsx")
print(marks)
print("Shape:", marks.shape)

# b) CSV file: iris.csv (UCI Machine Learning Repository)
iris = pd.read_csv("iris.csv")
print("\nb) Data read from iris.csv")
print(iris.head())
print("Shape:", iris.shape)
print("Columns:", iris.columns.tolist())
print(iris["species"].value_counts())

# c) Python dictionary
data = {"City": ["Hyderabad", "Vijayawada", "Guntur", "Tirupati"],
        "Customers": [420, 310, 185, 150],
        "Sales_Lakh": [52.4, 38.1, 21.7, 18.9]}
cities = pd.DataFrame(data)
print("\nc) DataFrame made from a dictionary")
print(cities)
print("Summary of the numeric columns:")
print(cities.describe().round(2))
