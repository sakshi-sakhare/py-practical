#slip no.26

#Q.1)Write a python program to remove all whitespaces from a given string. Display modified string.

# Accept input string
s = input("Enter a string: ")

# Remove all whitespaces
modified = s.replace(" ", "")

# Display modified string
print("Modified string:", modified)



#Q.2)

import pandas as pd

# Create DataFrame
data = pd.DataFrame({
    'Company': ['Pencil','Pencil','Pen','Pen','Eraser'],
    'Brand': ['Apsara','Natraj','Cello','Parkar','Apsara'],
    'Count': [15,20,25,35,20],
    'Price': [250,200,600,900,300]
}, index=['Pencil','Pencil','Pen','Pen','Eraser'])

print("Original DataFrame:\n", data)

# a) Find all rows with label "Pencil"
print("\nRows with label 'Pencil':\n", data.loc['Pencil'])

# b) Change Eraser count to 25
data.loc['Eraser','Count'] = 25
print("\nAfter changing Eraser count:\n", data)

# c) List only Company and Price columns
print("\nCompany and Price columns:\n", data[['Company','Price']])

# d) List rows with labels 'Pencil' and 'Pen'
print("\nRows with labels 'Pencil' and 'Pen':\n", data.loc[['Pencil','Pen']])

# e) Add a new column 'Colour'
data['Colour'] = ['Yellow','Yellow','Blue','Blue','Pink']
print("\nDataFrame after adding Colour column:\n", data)
