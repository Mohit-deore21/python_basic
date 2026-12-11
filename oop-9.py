#super method 
# super method is used to access of the parent class

class car:
    def __init__(self,type):
        self.type = type

    @staticmethod
    def start():
        print("car started")

    @staticmethod
    def stop():
        print("stop the car")

class toyota(car):
    def __init__(self, name,type):
        super().__init__(type)
        self.name = name
        super().start()

c1 = toyota("fortuner","electric")
print(c1.name)
print(c1.type)
#c1.start()

