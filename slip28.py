#slip 28
#Q1. Write a Python program using regular expressions to validate whether a given string matches the 
#pattern of three-letter words such as cat, cot, cut, mat, met, mud.

import re
                                            #OR CODE
# Accept string from user                                #import re
word = input("Enter a word: ")                           #w = input("Enter word: ")
                                                        #print("Valid" if re.fullmatch(r"(cat|cot|cut|mat|met|mud)", w) else "Invalid")
# Define regex pattern
pattern = r"^(cat|cot|cut|mat|met|mud)$"            

# Validate word
if re.fullmatch(pattern, word):
    print("Valid word")
else:
    print("Invalid word")



#Q.2)Write a python program to display all entries in a current directory and identify each as file or 
#folder. [Use getcwd() function to retrieve current directory]

import os

# Get current working directory
cwd = os.getcwd()
print("Current Directory:", cwd)

# List all entries
entries = os.listdir(cwd)

# Identify each entry
for entry in entries:
    path = os.path.join(cwd, entry)
    if os.path.isfile(path):
        print(f"{entry} - File")
    elif os.path.isdir(path):
        print(f"{entry} - Folder")
    else:
        print(f"{entry} - Other")

