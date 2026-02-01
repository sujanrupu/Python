try:
    num = int(input("Enter an integer : "))
except ValueError:
    print("Number entered is not an integer")


try:
    num = int(input("Enter an integer : "))
except ValueError:
    print("Number entered is not an integer")
else:
    print("Integer accepted")


try:
    num = int(input("Enter an integer : "))
except ValueError:
    print("Number entered is not an integer")
else:
    print("Integer accepted")
finally:
    print("The block will be always executed")