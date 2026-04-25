#Slip 3

#Q.1) Write a Python program that accepts value of m and n. Divides m by n and handles a 
#ZeroDivisionError if the user tries to divide by zero.

try:
    m = float(input("Enter value of m: "))
    n = float(input("Enter value of n: "))

    result = m / n
    print("Division =", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")



#Q.2) Write a python program to create a module containing factorial function, power dictionary and list
#of vowels. Save this as variables.py. Import variables module to print the factorial of n, print the 
#power of n, and second alphabet from the vowels list. (Accept n from user)

#module file(variables.py)

def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact = fact * i
    return fact
    
power = {
    1: 1,
    2: 4,
    3: 9,
    4: 16,
    5: 25
}
vowels = ['a', 'e', 'i', 'o', 'u']



# main file
import variables

n = int(input("Enter a number: "))

print("Factorial =", variables.factorial(n))
print("Power of n =", variables.power.get(n, "Not in dictionary"))
print("Second vowel =", variables.vowels[1])



#OR

#Q.2) Write a python program to accept a file name from user. If file exist display contents of file and 
#number of characters, words and lines in a file, otherwise display appropriate message.

try:
    filename = input("Enter file name: ")

    f = open(filename, "r")
    content = f.read()

    print("File Contents:\n")
    print(content)

    # Counting
    char_count = len(content)
    word_count = len(content.split())
    line_count = len(content.splitlines())

    print("Number of characters:", char_count)
    print("Number of words:", word_count)
    print("Number of lines:", line_count)

    f.close()

except FileNotFoundError:
    print("File does not exist.")
