#slip 10
#Q.1)Write a python program to create a DataFrame from list of 10 integer values. Display contents of 
#DataFrame and calculate sum, mean, median, mode, Standard deviation of DataFrame. 

import pandas as pd

# Create a list of 10 integers
data = [10, 20, 30, 40, 50, 50, 60, 70, 80, 90]

# Create DataFrame
df = pd.DataFrame(data, columns=['Numbers'])

# Display contents
print("--- DataFrame Contents ---")
print(df)

# Calculate and display statistics
print("\n--- Statistics ---")
print(f"Sum: {df['Numbers'].sum()}")
print(f"Mean: {df['Numbers'].mean()}")
print(f"Median: {df['Numbers'].median()}")
print(f"Mode: {df['Numbers'].mode()[0]}")  # [0] gets the first mode value
print(f"Standard Deviation: {df['Numbers'].std():.2f}")



#OR

#Q2. Write a Python program to create a class that acts as an iterator and generates the factorial series up 
#to n (1! + 2! + 3! + … + n!). (Accept input from the user)

class Factorial:
    def __init__(self, n):
        self.n, self.i, self.f = n, 1, 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.i > self.n: raise StopIteration
        self.f *= self.i  # Incremental factorial
        self.i += 1
        return self.f

# Accept input and display series
n = int(input("Enter n: "))
print("Series:", *Factorial(n))

