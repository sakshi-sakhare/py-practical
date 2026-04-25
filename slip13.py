#slip no.13
#Q1.Write a Python program to get the current time and demonstrate the following functions from the 
#time module:
#a) Convert the current time in seconds to a readable string
#b) Converts time in seconds to a struct_time in UTC

import time

# Get current time in seconds
now = time.time()

# a) Seconds to readable string
print("String:", time.ctime(now))

# b) Seconds to UTC struct_time
print("UTC Struct:", time.gmtime(now))



#Q.2)

#same as slip no.9 .Q.NO.1)

