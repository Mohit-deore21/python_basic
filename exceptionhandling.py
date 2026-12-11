# exception = an event that interrupt the flow of a program
                # (zeroDivionError, TypeError , ValueError)
                # 1.Try, 2.Except, 3.Finally

# try:
#         #Try same code
# except Exception:
#         #handle an exception
# finally:
#         #do same clean up


#good practice
try:
    number = int(input("enter the number:"))
    print(1/number)

except ZeroDivisionError:
    print("you cant divide by zero IDOIT!")
except ValueError:
    print("enter only number")

finally:
    print("do same cleanup here")


#Bad practice
# try:
#     number = int(input("enter the number:"))
#     print(1/number)
# except Exception:
#     print("samething is wrong")