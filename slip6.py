#slip no.6
#Q.1) write a python program that prompts the user to input two numbers and rises a typeError exception if the inputs are not numerical.

try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Numbers entered:", a, b)
except ValueError:
    raise TypeError("Inputs must be numerical values")



#Q.2)Q2. Create a following DataFrame named as “data”. Write the python code for the following

#Company Count Price
#Pencil  Apsara 15 250
#Pencil  Natraj 20 200
#Pen     Cello  25 600
#Pen     Parkar 35 900
#Eraser  Apsara 20 300

#a) Find all rows with the label “Pencil”. Extract all columns
#b) Change the count of Eraser as 25 instead of 20.
#c) List only the columns Company and Price.
#d) List only rows with labels ‘Pencil’ and ‘Pen’
#e) Delete column Count from the above DataFrame and display DataFrame..
#[20

import pandas as pd

data = pd.DataFrame({
'Item':['Pencil','Pencil','Pen','Pen','Eraser'],
'Company':['Apsara','Natraj','Cello','Parkar','Apsara'],
'Count':[15,20,25,35,20],
'Price':[250,200,600,900,300]
})

# a
print(data[data['Item']=='Pencil'])

# b
data.loc[data['Item']=='Eraser','Count']=25

# c
print(data[['Company','Price']])

# d
print(data[data['Item'].isin(['Pencil','Pen'])])

# e
data=data.drop('Count',axis=1)
print(data)
