# slip 1

#Q.1

import pandas as pd

mobile_data = { 'Mobile Name': ['iPhone 15', 'Samsung S23', 'Google Pixel 8', 'OnePlus 11', 'Xiaomi 13'],
                 'Price': [79900, 74999, 75999, 56999, 54999]
              }

df = pd.DataFrame(mobile_data)

print("Mobile Names and Prices DataFrame:")


print(df)



#Q2. Package vehicle with subpackage types (cars & bikes)
#cars.py

# file cars.py
def available_models():
    return ["Swift", "Baleno", "Creta", "City"]


    
# file bikes.py
def available_models():
    return ["Activa", "Pulsar", "Shine", "Splendor"]


    
# file main program
from vehicle.types import cars
from vehicle.types import bikes

print("Car Models:")
print(cars.available_models())

print("\nBike Models:")
print(bikes.available_models())



#OR


#Q2. List files in directory and count .py




import os

path = "."

files = os.listdir(path)

py_count = 0

print("Files in directory:")
for f in files:
    print(f)
    if f.endswith(".py"):
        py_count += 1

print("\nTotal .py files:", py_count)

# display content of one .py file
for f in files:
    if f.endswith(".py"):
        print("\nContent of", f)
        with open(f, "r") as file:
            print(file.read())
        break

