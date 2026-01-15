"""
Docstring for 12-Module and Package (Math Module)
### What is a Module

Modules refer to a file containing Python statements and definitions. 

Modules enable you to split parts of your program in different files for easier maintenance and better performance.

There are thousands of modules in Python. Some are built-in, others are user-created. 

We'll explore one module here called math. 

"""
### Math Module



import math




# As usual, let's see what this module is about with help()

help(math)

# so we got list of all the functions that are written/stored in this module. 
# let's try using sqrt

math.sqrt(4)   # if we simply right sqrt(), we'll get error. why. Because sqrt() is not default function (like say len()). sqrt() function belongs to math module. 

# But if you import sqrt() specifically, then you can access it just like that. 
# e.g.

from math import sqrt       # use ctrl + tab to get suggestions after import
sqrt(4)                     # we can use sqrt() now because in the above line, we are explicitly importing sqrt() function

# Continuing ahead

math.log10(100)

math.sqrt(60)

math.pi

# For mathematicials. (Others can ignore, not a big deal)

# If you remember, sin(90) = 1. 
# But math.sin() accepts value in radian, so we need to convert 90 degree in radian
print(math.sin(math.radians(90)))



### Date module

#Let's explore datetime module to get current date. 

#Since each module comes with its own function, you need to explore those functions as needed.

#One way is to use help()

#Other is google. 

from datetime import date

print(date.today())

today = date.today()
print(today)

print(today.day, today.month, today.year)       # ctrl+tab after today.

from datetime import datetime

print(datetime.now())         # This gives GMT time (IST = GMT + 5.30)

print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))        







