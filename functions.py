#functions 
    #block of reusable code 
    #A function is a reusable block of code that performs a specific task.
    # two type of function 1) built in function
    #                       2) user define
    #built in fuctions like 

       
        #print() Displays output
        #input() Takes user input
        #len() Returns the number of elements
        #type() Returns the data type
        #int() Converts a value into an integer
        #float() Converts a value into a float
        #str() Converts a value into a string
        #max() Returns the largest value
        #min() Returns the smallest value
        #sum() Returns the total of numeric values

def birthday(name):
    print(f"happy birthday to {name}!")
    print("to you")
    print("you are old\n")


birthday("bro")
birthday("mohit")


def birthday(name,age):
    print(f"happy birthday to {name}!")
    print("to you")
    print(f"you are {age} old\n")

birthday("mohit",21)


#return = statement used to end a function 
#         and send a result back to the caller 

def add(x,y):
    z = x + y
    return z

def sub(x,y):
    z = x - y
    return z

def multi(x,y):
    z = x * y
    return z

def divide(x,y):
    z = x / y
    return z

print(add(2,4))
print(sub(10,4))
print(multi(45,4))
print(divide(5,4))


def full_name(first,last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last


print(full_name("moHit","deore"))