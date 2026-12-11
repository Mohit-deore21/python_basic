#list 
    # A list stores multiple values in one variable. It is written using square brackets
    # mutable

marks = [20,24,26,29,20,15,"a"]
print(marks)
print(len(marks)) # len is us for the to find the lengh of list

#indexing 
    #List indexing starts from 0 . Negative indexing counts from the end. (from the 1)

print(marks[0])
print(marks[-2])
print(marks[4])

#slicing
    # Slicing extracts part of a list:

print(marks[0:4])
print(marks[-5:-2])
print(marks[1:-2])


#methods for the list
marks = [20,24,26,29,20,15]

a = [10,20,30]
a.append(40)    #Add one element
print(a)

a.insert(1,15)  #Add at a specific index
print(a)

a.extend([50,60])   #Add multiple elements
print(a)

a.remove(50)    #Remove a specific value
print(a)

a.pop(1)    #Remove an element by index
print(a)

print(a.index(20))   #Find the index of a value

print(a.count(20))  #Count how many times a value appears

a.sort() 
print(a)

a.reverse()
print(a)

a.clear()   #Remove all elements
print(a)


