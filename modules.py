#modules = A module in Python is simply a file containing Python code
#   two type of the modules  

#       built in modules = math, calender, 
#                 this are pre installed in the python 
#                 direct we we use like "import math"

#      external modules = numpy, pandas 
#               pip(python package manager) use for the manage & install library
#               installation = pip install pandas 


import math 
a = 16 
print(math.sqrt(a))

#import specific function

from math import factorial
b = 3
print(factorial(b))


#moduls =  A module is a single Python file (.py) that contains code, such as functions, variables, or classes.
#packages = A package is a directory that organizes multiple related Python modules.
#library = A library is a collection of reusable code that helps you perform specific tasks.



# virtual enviroment in the python 
        # A Virtual Environment is an isolated Python environment created for a particular project.
        # It allows you to install and manage Python libraries separately for each project without affecting other projects.

#command for creating virtual env
        #pip install virtualenv
        #virtualenv env     (REPLACE WITH ENV NAME LIKE MOHIT_ENV)
        #.\env\Scripts\Activate
        #deactivate


