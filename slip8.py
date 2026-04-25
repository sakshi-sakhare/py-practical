#slip no.8
#Q1. Write a python program to accepts value of radius from user and calculate the area of a circle using 
#function. (Use 3.14 as the value of π).

def area(r):
    return 3.14 * r * r

r = float(input("Enter radius: "))
a = area(r)

print("Area of circle:", a)



#Q2. Write a python program to create a list, string and tuple in python. Apply random module to display 
#unique multiple random elements from above created sequence type.

import random

# create list, string and tuple
l = [10, 20, 30, 40, 50]
s = "Python"
t = (1, 2, 3, 4, 5)

# display unique multiple random elements
print("Random from list:", random.sample(l, 3))
print("Random from string:", random.sample(s, 3))
print("Random from tuple:", random.sample(t, 3))

