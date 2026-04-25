#slip no.14
#Q.1)Write a python program to accept a string and substring from user. Check if a particular substring is 
#present at the beginning of the given string, give appropriate message. (Use RE module) 

import re

# Accept input
txt = input("Enter string: ")
sub = input("Enter substring: ")

# Check using re.search() with '^' anchor
if re.search('^' + re.escape(sub), txt):
    print(f"Yes, '{txt}' starts with '{sub}'")
else:
    print(f"No, substring not at the start")



#Q.2)Write a Python program to accept a file name and a byte position as input. If file exist open a file in 
#read mode and move the file pointer to the given byte position, prints the content of the file from 
#that position till end of file otherwise give appropriate message.

import os

# Accept input
file_name = input("Enter file name: ")
pos = int(input("Enter byte position: "))

# Check if file exists
if os.path.exists(file_name):
    with open(file_name, 'r') as f:
        # Move pointer and read to end
        f.seek(pos)
        print(f"Content from position {pos}:")
        print(f.read())
else:
    print("Error: File does not exist.")



#OR

#Q2. Write a python program to create a module containing factorial function, power dictionary and list
#of vowels. Save this as variables.py. Import variables module to print the factorial of n, print the 
#power of n, and second alphabet from the vowels list. (Accept n from user)

# variables.py
import math

# Factorial function
def fact(n):
    return math.factorial(n)

# Power dictionary (n: n^2)
def get_pwr(n):
    return {n: n**2}

# List of vowels
vows = ['a', 'e', 'i', 'o', 'u']

import variables as v

# Accept input
n = int(input("Enter n: "))

# Use module components
print(f"Factorial: {v.fact(n)}")
print(f"Power Dict: {v.get_pwr(n)}")
print(f"Second Vowel: {v.vows[1]}")
