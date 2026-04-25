#slip 19

#Q1. Write a Python program to shuffle a deck of card. Display the cards obtained by a user in 5 
#attempts.

import random

# Create a deck of cards
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

deck = [rank + " of " + suit for suit in suits for rank in ranks]

# Shuffle the deck
random.shuffle(deck)

# Display 5 cards for user
print("Your 5 cards are:")
for i in range(5):
    print(deck[i])



#Same as Q. 2 of Slip no. 2(IPL dataframe)
