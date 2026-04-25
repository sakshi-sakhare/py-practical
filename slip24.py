#slip no.24

#Q1. Write a python program to extract number from a given string and display extracted number

import re

# Accept input string
text = input("Enter a string: ")

# Extract all numbers
numbers = re.findall(r'\d+', text)

# Display extracted numbers
print("Extracted numbers:", numbers)



#Q. 2)Write a Python program that calculates the pass or fail status of multiple students.
#a) Define a function check_pass_fail(marks) to return "Pass" if marks ≥ 40, otherwise "Fail".
#b) Accept number of students and their marks.
#c) Display each student’s result.
#d) Print the total count of students who passed and failed.

# Function to check pass/fail
def check_pass_fail(m): return "Pass" if m>=40 else "Fail"

n = int(input("Number of students: "))
marks = [int(input(f"Marks of student {i+1}: ")) for i in range(n)]

pass_count = fail_count = 0
for i, m in enumerate(marks,1):
    r = check_pass_fail(m)
    print(f"Student {i}: {r}")
    pass_count += r=="Pass"
    fail_count += r=="Fail"

print("Total Passed:", pass_count)
print("Total Failed:", fail_count)



