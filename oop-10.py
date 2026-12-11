#polymorphism 
#   when the same operater is allowed to have
#   different meaning according to the context

class complex:
    def __init__(self,real,imag):
        self.real = real
        self.imag = imag

    def shownumber(self):
        print(self.real,"i +",self.imag,"j")

    def __add__(self,num2):                  #dunder function
        newreal = self.real + num2.real
        newimg = self.imag + num2.imag
        return complex(newreal,newimg)
    
num1 = complex(1,3)
num1.shownumber()

num2 = complex(2,4)
num2.shownumber()

num3 = num1 + num2
num3.shownumber()
# num3 = num1.add(num2)
# num3.shownumber()
