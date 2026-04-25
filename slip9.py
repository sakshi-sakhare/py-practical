#slip 9
#Q.1) Write a python program to accepts a value of n and create a generator that yields even numbers up to n

def even(n):
    for i in range(2, n+1, 2):
        yield i

n = int(input("Enter n: "))

for x in even(n):
    print(x)



#Q.2)

import pandas as pd

# a) Create DataFrames Student 1 and Student 2
data1 = {
    'ID': ['S1', 'S2', 'S3', 'S4', 'S5'],
    'Name': ['Anita', 'Sakshi', 'Om', 'Raj', 'Kanika'],
    'Age': [18, 23, 20, 21, 20]
}

data2 = {
    'ID': ['S2', 'S4', 'S5', 'S6', 'S7'],
    'City': ['Pune', 'Nashik', 'Mumbai', 'Delhi', 'Nanded'],
    'Marks': [97, 78, 86, 66, 54]
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

print(df1)
print(df2)

#join  the two dataframes in third frame 
df3 = pd.merge(df1, df2, on='ID', how='inner')

#display third frame
print(df3)



#OR

#Q2. Write a python program using user define function to accept a number and perform the following 
#task:
#a) Check number is Armstrong or not.
#b) Calculate and display sum of digits till single digit [e.g. - 558 = 18 = 9]

# a) Check Armstrong
def is_armstrong(n):
    s = str(n)
    return sum(int(d)**len(s) for d in s) == n

# b) Single Digit Sum (Digital Root)
def single_digit(n):
    return (n - 1) % 9 + 1 if n > 0 else 0

num = int(input("Enter number: "))
print(f"Armstrong: {is_armstrong(num)}")
print(f"Single digit sum: {single_digit(num)}")
