# finally runs if there is a error or if there is no error

print("Try program")
print("hbhhjy")
try:
    num=int(input("Enter a number:"))
    c=100/num
    print("Result:",c)
# except ValueError:
#     print("Enter a valid number")
# except ZeroDivisionError:
#     print("cannot divide by zero")
# else:
#     print("Program completed")
finally:
    print("this mandatory")