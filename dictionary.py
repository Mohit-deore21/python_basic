#dictionary
    #A dictionary stores information as key: value pairs.

marks = {
 "Math": 95,        #{key : value}
 "Physics": 97,
 "Chemistry": 98
}
print(marks)

#adding
marks["English"] = 95
print(marks)

#update
marks["Physics"] = 99
print(marks)

#get
print(marks.get("Math"))

#pop
marks.pop("Physics")
print(marks)


print(marks.keys())
print(marks.values())

for i in marks:
    print(i)



#slicing & indexing 
    # Dictionaries do not support slicing

'''print(marks[0])
print(marks[1])    # multi line comment 
print(marks[1:4])
print(marks.clear())'''