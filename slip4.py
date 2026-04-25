#slip 4

#Q1. Write a Python program to create a list of elements. Shuffle the elements of a given list and display 
#the list. [Hint: Use random.shuffle()]

import random

list = [1, 2, 3, 4, 5]

print("Original List:", list)

# Shuffle list
random.shuffle(list)

print("Shuffled List:", list)



# Q.2) Create a following DataFrame named as “data”. Write the python code for the following commands. 
# a) Find all rows with the label “Pencil”. Extract all columns 
# b) Change the Eraser count as 25 instead of 20.
# c) List only the columns Company and Price.
# d) List only rows with labels ‘Pencil’ and ‘Pen’
# e) Rename Column Count as Quantity and display DataFrame.



import pandas as pd

data = pd.DataFrame({
    "Company": ["Apsara", "Natraj", "Cello", "Parkar", "Apsara"],
    "Count": [15, 20, 25, 35, 20],
    "Price": [250, 200, 600, 900, 300]
}, index=["Pencil", "Pencil", "Pen", "Pen", "Eraser"])

print(data)

#a) Find all rows with label “Pencil” (all columns)

print(data.loc["Pencil"])

#b) Change Eraser count = 25 instead of 20
data.loc["Eraser", "Count"] = 25
print(data)

#c) List only Company and Price columns
print(data[["Company", "Price"]])

#d) List only rows with labels ‘Pencil’ and ‘Pen’
print(data.loc[["Pencil", "Pen"]])

#e) Rename column Count → Quantity
data.rename(columns={"Count": "Quantity"}, inplace=True)
print(data)



#OR

#Q2. Write a python program for following
#a) Create a file which stores the first name, middle name and last name of your 5 friends 
#b) Display contents of file
#c) Append other 5 friend’s names
#d) Display modified file contents


friends1 = ["Amit Kumar Sharma\n", "Priya Devi Singh\n", "Rahul Dev Gupta\n", "Sneha Raj Patel\n", "Vikram Jeet Singh\n"]
friends2 = ["Anjali Rani Das\n", "Rohan Lal Mehra\n", "Kavita Devi Rao\n", "Suresh Chandra Jha\n", "Manish Pal Tyagi\n"]

#a)create  and write
with open("f.txt", "w") as f: f.writelines(friends1)

# b) Display
print("Initial:\n", open("f.txt").read())

# c) Append
with open("f.txt", "a") as f: f.writelines(friends2)

# d) Display modified
print("Modified:\n", open("f.txt").read())
