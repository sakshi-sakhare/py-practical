#slip no 27
#Q.1`)Write a Python program that generates a random radius and computes the circumference of a circle 
#using the math module. (Use 3.14 as the value of π)

import random
import math

# Generate a random radius between 1 and 20
radius = random.randint(1, 20)

# Use 3.14 as pi
pi = 3.14

# Compute circumference
circumference = 2 * pi * radius

# Display results
print("Random radius:", radius)
print("Circumference of circle:", circumference)



#Q.2) Write a python program to check the validity of a password given by the user. The password should 
#satisfy the following criteria: 
#a) Contain at least 1 letter between a and z 
#b) Contain at least 1 number between 0 and 9 
#c) Contain at least 1 character from $, #, @ 
#d) Minimum length of password: 6 
#e) Maximum length of password: 12

import re

pw = input("Enter password: ")

if (re.search(r"[a-z]", pw) and re.search(r"\d", pw) and 
    re.search(r"[$#@]", pw) and 6 <= len(pw) <= 12):
    print("Valid password")
else:
    print("Invalid password")
