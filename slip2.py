#Slip 2

#Q1. Count vowels, consonants and special symbols


str1 = input("Enter a string: ")

vowels = 0
consonants = 0
special = 0

for ch in str1:
    if ch.lower() in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    else:
        special += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Special symbols:", special)



#Q2. Create IPL DataFrame


import pandas as pd

data = {
    "Player": ["Hardik Pandya","K L Rahul","Andre Russel","Jasprit Bumrah","Virat Kohli","Rohit Sharma"],
    "Team": ["Mumbai Indians","Kings Eleven","Kolkata Knight Riders","Mumbai Indians","RCB","Mumbai Indians"],
    "Category": ["Batsman","Batsman","Batsman","Bowler","Batsman","Batsman"],
    "BidPrice": [13,12,None,10,17,None],
    "Runs": [1000,2400,900,200,3600,3700]
}

df = pd.DataFrame(data)

print(df)



#a) Retrieve first 2 rows

print(df.head(2))



#b) Retrieve last 3 rows

print(df.tail(3))



#c) Check null values

print(df.isnull())



#d) Remove rows with null values

print(df.dropna())



#OR

#Q.3)custom exception class marks between 0 to 100


class InvalidMarksError(Exception):
    pass

def calculate_grade(marks):
    try:
        
        marks = float(marks)
        
    
        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100.")
        
    
        if marks >= 75:
            grade = "Distinction"
        elif marks >= 60:
            grade = "First Class"
        elif marks >= 50:
            grade = "Second Class"
        elif marks >= 40:
            grade = "Pass Class"
        else:
            grade = "Fail"
            
        print(f"Marks: {marks}, Grade: {grade}")

    except ValueError:
        print("Invalid Input: Please enter a numeric value.")
    except InvalidMarksError as e:
        print(f"Out of Range Error: {e}")

        
user_input = input("Enter student marks: ")
calculate_grade(user_input)

