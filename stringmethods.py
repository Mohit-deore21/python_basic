#string methods 
#string is immutable (not a changeble)
#

name = "mohit"
print(type(name))

#upper method 
name = name.upper()
print(name)  # this is actually save in the memory like that doing 

#lower method
print(name.lower())

#find method
print(name.find("OH"))

#replace method 
print(name.replace("MOHIT","rohit"))

#capitalize
print(name.capitalize())

print("######")
#indexing & slicing 
print(name[0])
print(name[3])
print(name[-2])

print(name[1:4])
print(name[1:-1])