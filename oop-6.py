#Abstraction
    # hiding the implementation details of a class and only 
    # showing the essential details

class car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.acc = True
        self.brk = True
        self.clutch = True
        print("car is start")

c1 = car()
c1.start()


# Encapsulation 
    #wrapping data and function into a single unit (object)

class CoffeeMachine:
    def __init__(self):

        self.water_temp = 20  
        self.beans_grams = 50

    def heat_water(self):
        self.water_temp = 95

    def grind_beans(self):
        self.beans_grams -= 10

    
    def make_coffee(self):
        self.heat_water()
        self.grind_beans()
        return "Here is your fresh coffee!"


machine = CoffeeMachine()
print(machine.make_coffee())  