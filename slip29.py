#slip no.29



#Q1. Write a python program to create a DataFrame using Iris.csv file. Display the contents of 
#DataFrame and statistical information of DataFrame.

import pandas as pd


df = pd.read_csv("Iris.csv") 


print("DataFrame:\n", df)

print("\nStatistical Information:\n", df.describe())



#Q.2)20 marks questions in same as slip 18(valid mobile no.)
