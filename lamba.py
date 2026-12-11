#lamba functions 

def double(x):
    return x*2

print(double(3))

#using lamba function
double = lambda x: x*2
print(double(3))


add = lambda x,y: x+y
print(add(7,4))

#inside the function we use lambda function
def apply(fx,value):
    return 6 + fx(value)

print(apply(lambda x: x*x,2 ))



