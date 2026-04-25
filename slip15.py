#slip no.15
#Q.1)

import time

# Get current time in seconds
now = time.time()

# a) Seconds to UTC struct_time
st = time.gmtime(now)
print("UTC Struct:", st)

# b) struct_time to formatted string
print("Formatted:", time.strftime("%Y-%m-%d %H:%M:%S", st))



#Q.2)Write a python program to check weather given url is valid or not? (for Ex: 
#https://www.yahoo.com)


import re
url="https://www.yahoo.com"
pattern=r"https?://www\.[a-zA-Z0-9]+\.[a-z]{2,}"
if re.match(pattern,url):
    print("valid url")
else:
    print("invalid url")
