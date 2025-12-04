import pandas as pd
import numpy as np

data = {
    'Id': [1, 2, 3, 4],
    'Name': ['Pankaj', 'Meghna', 'David', 'Lisa'],
    'Role': ['CEO', np.nan, np.nan, np.nan],
    'Salary': [100, 200, np.nan, np.nan]
}

df = pd.DataFrame(data)
print("Initial DataFrame:")
print(df)

print("\nInitial 2 rows:")
print(df.head(2))

print("\nLast 2 rows:")
print(df.tail(2))

print("\nTotal number of null values in the DataFrame:")
print(df.isnull().sum().sum())

print("\nDetailed information of the DataFrame:")
df.info()

droppedrows = df.dropna(axis=0)
print("\nDataFrame after dropping all rows with null values:")
print(droppedrows)

droppedcols = df.dropna(axis=1)
print("\nDataFrame after dropping all columns with null values:")
print(droppedcols)

filledsalary = df.copy()
filledsalary['Salary'] = filledsalary['Salary'].fillna(300)
print("\nDataFrame after filling null values in 'Salary' column with 300:")
print(filledsalary)

filledrole = filledsalary.copy()
filledrole['Role'] = filledrole['Role'].fillna('CEO')
print("\nDataFrame after filling null values in 'Role' column with 'CEO':")
print(filledrole)
