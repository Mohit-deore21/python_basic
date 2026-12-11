# use the function in the class 


# class student:

#     collage_name = "mcoerc"
#     def __init__(self,fullname,marks):
#         self.name = fullname
#         self.marks = marks
#         print("adding new student in the database")

#     def welcome(self):
#         print("welcome",self.name)

#     def get_marks(self):
#         return self.marks

# s1 = student("mohit",34)
# print(s1.name,s1.marks)    
# s1.welcome()
# print(s1.get_marks())




class student:
    def __init__(self,name,marks):
        self.name = name 
        self.marks = marks

    def avg(self):
        sum = 0 
        for val in self.marks:
            sum += val
        print(sum/3)

s1 = student("mohit",[21,21,43])
print(s1.name,s1.marks)
s1.avg()




