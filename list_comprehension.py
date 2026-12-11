#list comprehension = a concise way to create lists in python compact
                        # and easier to read than traditional loops 
            #formula  =  [expression for the value in iterable if condition]

double = []
for x in range(1,10):
    double.append(x * 2)

print(double)

double = [x*2 for x in range(1,10)]
print(double)

fruits = ["mango","apple","banana","coconut"]
fruits = [ fruit.upper() for fruit in fruits]
print(fruits)


numbers = [1,2,-1,3,-3,-4,4,5,6]
posi_numbers = [number for number in numbers if number >= 0]
print(posi_numbers)
