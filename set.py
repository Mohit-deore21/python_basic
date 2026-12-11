#set
    #A set stores unique values and is written using curly brackets {} .
    #Unindexed — you cannot access elements using indexing like my_set[0].
number = {1,2,4,6,8,9}
print(number)

#adding
number.add(10)
print(number)

#remove
number.remove(10)
print(number)

#update
number.update([11,21])
print(number)

#union
a = {1,2,3}         #Union — combines both sets
b = {2,6,5}
print(a.union(b))

#intersection              #Intersection — finds common elements
print(a.intersection(b)) 

#empty set
a = set()
print(type(a))

#len 
print(len(number))

#indexing & slicing not posible in set 

for i in number:
    print(i)

print("####")
set = {1,2,3,4,5}
my_list = list(set)
print(my_list)
print(type(my_list))
print(my_list[1:3])
print(my_list[2])
print(my_list[0])