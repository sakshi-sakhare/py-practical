#slip no.17

#Q1. Write a Python program to accept a string and replace all occurrences of a spaces with a colon and 
#comma with dot. Display modified string.

# Accept string from user
s = input("Enter a string: ")

# Replace space with colon
s = s.replace(" ", ":")

# Replace comma with dot
s = s.replace(",", ".")

# Display modified string
print("Modified string:", s)



#Q2. Write a python program to create a list, string and tuple in python. Apply random module 
#to display unique multiple random elements from above created sequence type.

import random

# Create list, string and tuple
l = [10, 20, 30, 40, 50]
s = "PYTHON"
t = (1, 2, 3, 4, 5)

# Display unique random elements
print("Random elements from list:", random.sample(l, 3))
print("Random elements from string:", random.sample(s, 3))
print("Random elements from tuple:", random.sample(t, 3))

#Same as Slip no. 12👆

#OR
#Q.2)same as slip no.9 armstrong no.
