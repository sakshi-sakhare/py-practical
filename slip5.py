# slip 5
#Q.1)Q1. Write a python program to accept a string, find all words that do not contain vowels.



# Accept a string from user
s = input("Enter a string: ")

# Split the string into words
words = s.split()

# Vowels
vowels = "aeiouAEIOU"

print("Words without vowels are:")

for word in words:
    if not any(v in word for v in vowels):
        print(word)



#Q2. Write a python program to create a list of prime numbers between m and n using List 
#comprehension. (Accept the value of m and n from user, m should be less than n)


m = int(input("Enter value of m: "))
n = int(input("Enter value of n: "))

if m >= n:
    print("m should be less than n")
else:
    primes = [num for num in range(m, n+1) 
              if num > 1 and all(num % i != 0 for i in range(2, int(num**0.5)+1))]

    print("Prime numbers between", m, "and", n, "are:")
    print(primes)
