#Inheritance 
#   when one class derived the properties & method of the another class


#single inheritance
class car:
    @staticmethod
    def start():
        print("car started")

    @staticmethod
    def stop():
        print("stop the car")

class toyota(car):
    def __init__(self, name):
        self.name = name

c1 = toyota("fortuner")
c1.stop()
c1.start()


#multi-level inheritance

        #     base
        #       |  
        #       |                     
        #    derived
        #       |
        #       |
        #     derived

class car:
    def start(self):
        print(self.name,"car started")

    def stop(self):
        print(self.name,"stop the car")

class toyota(car):
    def __init__(self, name):
        self.name = name

class mahindra(car):
    def __init__(self,name):
        self.name = name
        
c1 = toyota("fortuner")
c2 = mahindra("thar")
c1.start()
c2.stop()



#multiple inheritance 

#           base 1      base 2 
#               \           /
#                \         /
#                    
#               derived class
#     

class a:
    x = "welcome to class a"

class b:
    y = "welcome to class b"

class c(a,b):
    z = "welcome to class c"

c1 = c()
print(c1.x)
print(c1.y)
print(c1.z)