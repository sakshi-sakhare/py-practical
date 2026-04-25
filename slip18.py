#slip 18

#Q.1)

import os

# Get current directory
path = os.getcwd()

# List files and folders
items = os.listdir(path)

# Display items
print("Files and folders in current directory:")
for i in items:
    print(i)

#Q2. Write a Python program to validate mobile number based on following criteria
#a) The first digit should contain numbers between 6 to 9.
#b) The rest 9 digit can contain any number between 0 to 9.
#c) The mobile number can have 11 digits also by including 0 at the starting.
#d) The mobile number can be of 12 digits also by including 91 at the starting

import re

mobile = input("Enter mobile number: ")

pattern = r"^(0|91)?[6-9][0-9]{9}$"

if re.match(pattern, mobile):
    print("Valid Mobile Number")
else:
    print("Invalid Mobile Number")

