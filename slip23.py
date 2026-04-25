#slip no.23
#Q1. Write a Python program that defines a function productInfo() which accepts a product name and its 
#price. The function should display the product name only if its price is less than Rs.100. If no price 
#is provided, the function should assume the default price to be Rs.100

# Function to display product info
def productInfo(name, price=100):
    if price < 100:
        print("Product Name:", name)

# Test the function
productInfo("Notebook", 50)   # Price < 100, will display
productInfo("Pen", 150)       # Price >= 100, will not display
productInfo("Pencil")         # No price provided, default = 100, will not display



#Q.2)

import time
from datetime import datetime

# Current local and UTC time
print("Local:", time.ctime())
print("UTC  :", time.strftime("%d-%m-%Y %H:%M:%S", time.gmtime()))

# Accept date-time string and parse
dt = input("Enter date-time (DD-MM-YYYY HH:MM:SS): ")
dt_obj = datetime.strptime(dt, "%d-%m-%Y %H:%M:%S")

# Display in two custom formats
print("Format 1:", dt_obj.strftime("%A, %d %B %Y %I:%M %p"))
print("Format 2:", dt_obj.strftime("%Y/%m/%d %H:%M:%S"))



#OR(same as slip no. 11) ans->below code

#Q.2)Write a Python program that accepts a string from the user and performs the following tasks:
#a) Split the string into individual words.
#b) Identify and display all words that do not contain any vowels (a, e, i, o, u), ignore case while 
#checking for vowels.
#c) Sort and display these words in alphabetical order.
#d) Display the total count of such words.

# Accept string input
text = input("Enter a string: ")

# a) Split string into words
words = text.split()

# b) Identify words without vowels
no_vowel_words = [w for w in words if not any(c in 'aeiouAEIOU' for c in w)]

# c) Sort words alphabetically
no_vowel_words.sort()

# d) Display words and total count
print("Words without vowels:", no_vowel_words)
print("Total count:", len(no_vowel_words))
