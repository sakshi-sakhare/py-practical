#slip 11
#Q1. Write a python code to a create a list of 10 integer numbers. Display square of all elements of list.
#(Use a lambda function with map())

# Create a list of 10 integers (1 to 10)
nums = list(range(1, 11))

# Use lambda with map to square them
squares = list(map(lambda x: x**2, nums))

print("Original List:", nums)
print("Squared List:", squares)



#Q2. Write a Python program that accepts a string from the user and performs the following tasks:
#a) Split the string into individual words.
#b) Identify and display all words that do not contain any vowels (a, e, i, o, u), ignore case while 
#checking for vowels.
#c) Sort and display these words in alphabetical order.
#d) Display the total count of such words.

# Accept input
text = input("Enter a string: ")

# a) Split into words
words = text.split()

# b) Identify words with NO vowels (case-insensitive)
vowels = "aeiou"
no_vowel_words = [w for w in words if all(c.lower() not in vowels for c in w)]

# c) Sort alphabetically
no_vowel_words.sort()

# Display results
print("Words without vowels (sorted):", no_vowel_words)

# d) Total count
print("Total count:", len(no_vowel_words))

