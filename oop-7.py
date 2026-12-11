#del keyword 

# class student:
#     def __init__(self,name):
#         self.name = name

# s1 = student("mohit")
# del s1 
# print(s1) 



# Private (like) attributes & methods
#        used only within the class and are not accessible 
#        from outside the class 
#for the private we use __ for attributes & method

class bank:
    def __init__(self,acc_no,acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass

    def pass_reset(self):
        print(self.__acc_pass)

acc1 = bank("2344","gye663")
print(acc1.acc_no)
print(acc1.pass_reset())
