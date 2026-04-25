
#slip 12
#Q.1) Create a data.csv file containing employee name, designation, salary of an employee. Write a 
#python program to create a DataFrame using data.csv and display the contents of DataFrame with 
#statistical information of dataframe.

import pandas as pd

# 1. Create data.csv with short names and headers
csv_data = """Name,Job,Sal
Abi,Dev,95000
Bob,DS,105000
Cal,PM,110000
Dee,UX,88000
Eli,QA,75000"""

with open('data.csv', 'w') as f:
    f.write(csv_data)

# 2. Load DataFrame
df = pd.read_csv('data.csv')

# 3. Display Data and Statistical Information
print("--- Employee Data ---")
print(df)

print("\n--- Summary Statistics ---")
print(df.describe())



#Q.2) Write a python program to create a list, string and tuple in python. Apply random module to display 
#unique multiple random elements from above created sequence type.

import random

# Create sequences
lst = [10, 20, 30, 40, 50]
txt = "PYTHON"
tpl = (1.1, 2.2, 3.3, 4.4)

# Get 2 unique random elements from each
print("List:", random.sample(lst, 2))
print("String:", random.sample(txt, 3))
print("Tuple:", random.sample(tpl, 2))
