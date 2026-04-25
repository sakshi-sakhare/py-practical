#slip 20

#Q.1)Write a python program to accept a string, Count total number of vowels, consonants and special 
#symbols from it.
#(same as slip no.2)

# Accept string from user
s = input("Enter a string: ")

vowels = consonants = special = 0

for char in s:
    if char.isalpha():
        if char.lower() in 'aeiou':
            vowels += 1
        else:
            consonants += 1
    elif not char.isdigit() and not char.isspace():
        special += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Special symbols:", special)

#Q.2)

# Accept file name and byte position from user
filename = input("Enter file name: ")
position = int(input("Enter byte position: "))

try:
    with open(filename, 'r') as f:
        # Move file pointer to given byte position
        f.seek(position)
        # Read and display content from that position
        content = f.read()
        print("File content from byte", position, ":\n", content)
except FileNotFoundError:
    print("File does not exist!")

#OR

#Q.2)

import pandas as pd

# Create DataFrame
data = {
    'school': ['S1','S2','S3','S4','S5','S6'],
    'class': ['S001','S002','S003','S004','S005','S006'],
    'name': ['Asha','Fransis','Charlie','David','Shyam','Eashel'],
    'date_of_birth': ['15/05/2002','17/05/2002','16/02/1999','25/09/1998','11/05/2002','15/09/1997'],
    'age': [12,12,13,14,12,16],
    'height': [173,192,186,167,151,159],
    'weight': [35,32,33,30,31,32],
    'address': ['Street1','Street2','Street3','Street4','Street5','Street6']
}

df = pd.DataFrame(data)

# a) Group by school
grouped = df.groupby('school')

# b) Display type of GroupBy object
print("Type of grouped object:", type(grouped))

# c) Mean, min, max of age for each school
age_stats = grouped['age'].agg(['mean','min','max'])
print("\nAge statistics for each school:\n", age_stats)

# d) Count number of students whose weight > 32
count_weight = (df['weight'] > 32).sum()
print("\nNumber of students with weight > 32:", count_weight)
