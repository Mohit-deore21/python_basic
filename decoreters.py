#decoreters = A decorator in Python is a design pattern that 
# lets you add new functionality to an existing function, method, or class
# without modifying its original source code


def greet(fx):
    def mfx():
        print("good morning")
        fx()
        print("thanks for use this function")
    return mfx

@greet
def hello():
    print("hello world")
hello()


#but for the arguments we use 
def greet(fx):
    def mfx(*args, **kwargs):   #(tuple, dict)
        print("good morning")
        fx(*args, **kwargs)
        print("thanks for use this function")
    return mfx

@greet
def add(a,b):
    print(a+b)

add(3,4)


