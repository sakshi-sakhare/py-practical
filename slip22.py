#slip 22

#Q. 1) same as slip no. 3(zeroDivisionError)

#Q.2) dataframe student1 and student 2

import pandas as pd

# Create DataFrames
s1 = pd.DataFrame({'ID':['S1','S2','S3','S4','S5'],
                   'Name':['Anita','Sakshi','Om','Raj','Kanika'],
                   'Age':[18,23,20,21,20]
                  })
s2 = pd.DataFrame({'ID':['S2','S4','S5','S6','S7'],
                   'City':['Pune','Nashik','Mumbai','Delhi','Nanded'],
                   'Marks':[97,78,86,66,54]
                  })

# Display DataFrames
print("Student1:\n", s1)
print("\nStudent2:\n", s2)

# Merge DataFrames
merged = pd.merge(s1, s2, on='ID', how='outer')

# Display merged DataFrame
print("\nMerged DataFrame:\n", merged)



#OR(same as slip no.10) factorial

from math import factorial

class FactSeries:
    def __init__(self, n): self.n, self.i = n, 1
    def __iter__(self): return self
    def __next__(self):
        if self.i > self.n: raise StopIteration
        f = factorial(self.i); self.i += 1; return f

n = int(input("Enter n: "))
for f in FactSeries(n): print(f, end=' ')
