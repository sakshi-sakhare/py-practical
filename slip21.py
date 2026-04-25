#slip 21
#Q.1)Create a DataFrame from a dictionary {Subject_Name : Marks} and display the first 5 rows and 
#last 5 rows of DataFrame

import pandas as pd

# Create dictionary
data = {'Subject_Name': ['Math','Physics','Chemistry','Biology','English','History','Geography'],
        'Marks': [85, 90, 78, 88, 92, 76, 81]}

# Create DataFrame
df = pd.DataFrame(data)

# Display first 5 rows
print("First 5 rows:\n", df.head())

# Display last 5 rows
print("\nLast 5 rows:\n", df.tail())



#Q.2)Write a Python program that accepts a filename from the user, opens the file in read mode and 
#display the contents of files. The program should compute and display the total number of 
#characters (including spaces), words, and lines present in the file. If file does not exist give 
#appropriate message.


filename = input("Enter file name: ")

try:
    with open(filename, 'r') as f:
        text = f.read()
        print("File Content:\n", text)
        print("Characters:", len(text))
        print("Words:", len(text.split()))
        print("Lines:", text.count('\n') + 1 if text else 0)
except FileNotFoundError:
    print("File does not exist!")
