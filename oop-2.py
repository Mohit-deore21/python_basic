#init function 
# constructor 
#     all classes have a function called __init_(), which is always executed when the object is being initiated 

class student:

    #defult constructer
    def __init__(self,fullname,marks):
        pass

    #parameterized constructer
    def __init__(self,fullname,marks):
        self.name = fullname
        self.marks = marks
        print("adding new student in the database")


s1 = student("mohit",34)
print(s1.name,s1.marks)

s2 = student("rohit",45)
print(s2.name,s2.marks)


