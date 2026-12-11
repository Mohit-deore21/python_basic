#static method 
    #method that dont use the self parameter (work on class level)

class car:
    @staticmethod
    def hello():
        print("hello")

c1 = car()
c1.hello()
