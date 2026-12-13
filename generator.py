#generator in python
    #  A generator in Python is a special type of function or expression that
    #  returns an iterator, producing a sequence of values one at a time on 
    #  demand rather than computing and storing them all in memory at once

def my_generator():
    for i in range(5):
        yield i

gen = my_generator()
print(next(gen))
print(next(gen))
print(next(gen))

