#class & instance (Attributes) 
# class.attr
# obj.attr

class student:

    collage_name = "mcoerc"
    def __init__(self,fullname,marks):
        self.name = fullname
        self.marks = marks
        print("adding new student in the database")


s1 = student("mohit",34)
print(s1.name,s1.marks)     #obj attiribute
print(student.collage_name) #class Attribute


