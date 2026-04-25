#slip no.16



#Q.1)Write a Python program using regular expressions to validate whether a given string matches the 
#pattern of three-letter words such as bit, but, bat, hit, hut, hat.

import re

# Pattern: Starts with 'b' or 'h', any vowel in middle, ends with 't'
pattern = r'[bh][aeiou]t'

word = input("Enter a 3-letter word: ").lower()

if re.fullmatch(pattern, word):
    print(f"'{word}' is a match!")
else:
    print("No match.")



#Q.2) Consider a following record in DataFrame IPL
#Create above DataFrame in python and write python code for following
#a) Retrieve first 2 rows
#b) Retrieve last 3 rows
#c) Add null values in DataFrame.
#d) Find most expensive player.
#e) Print total players per team.

import pandas as pd
import numpy as np

# Create DataFrame
data = {
    'Player': ['Hardik', 'KL Rahul', 'Russel', 'Bumrah', 'Virat', 'Rohit'],
    'Team': ['MI', 'KXIP', 'KKR', 'MI', 'RCB', 'MI'],
    'Cat': ['Bat', 'Bat', 'Bat', 'Bowl', 'Bat', 'Bat'],
    'Bid': [13, 12, 7, 10, 17, 15],
    'Runs': [1000, 2400, 900, 200, 3600, 3700]
}
df = pd.DataFrame(data)

# a) First 2 rows
print(df.head(2))

# b) Last 3 rows
print(df.tail(3))

# c) Add null values (Setting Virat's runs to NaN)
df.loc[4, 'Runs'] = np.nan

# d) Most expensive player
expensive = df.loc[df['Bid'].idxmax(), 'Player']
print(f"\nMost Expensive: {expensive}")

# e) Total players per team
print("\nPlayers per Team:\n", df['Team'].value_counts())

