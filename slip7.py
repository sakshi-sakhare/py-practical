
#slip 7
#1. Write a python program to accept a string, extract all words that start with a capital letter and 
#remove all special characters from a string. Display modified string. (Accept input from user)

import re

# Accept string from user
s = input("Enter a string: ")

# Remove special characters
modified = re.sub(r'[^A-Za-z ]', '', s)

# Extract words starting with capital letter
result = []
for word in modified.split():
    if word[0].isupper():
        result.append(word)

print("Words starting with capital letter:", result)
print("Modified string:", modified)



f1 = input("Enter source file: ")
f2 = input("Enter destination file: ")

try:
    s = open(f1).read()
    open(f2, "w").write(s)

    print(s)
    print("Lines:", s.count("\n")+1)
    print("Words:", len(s.split()))
    print("Characters:", len(s))

except:
    print("File does not exist")
