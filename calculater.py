operator = input("enter the operator (+ - * /): ")

num1 = float(input("enter the number 1st: "))
num2 = float(input("enter the number 2nd: "))

if operator == "+":
    result = num1+num2
    print(round(result,3))
elif operator == "-":
    result = num1+num2
    print(round(result,3))
elif operator == "*":
    result = num1*num2
    print(round(result,3))
elif operator == "/":
    result = num1/num2
    print(round(result,3))
else:
    print(f"operator {operator} not a valid")
