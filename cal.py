print("---------Your Calculator-----------")
while True:
    num1=int(input("enter your number1: "))
    num2=int(input("enter your number2: "))

    n=input('enter your operation(*,+,-,/): ')
    if n == "*":
        print(num1 * num2)
    elif n == "+":
        print(num1 + num2)
    elif n == "-":
        print(num1 - num2)
    elif n == "/":
        if num2 != 0:
            print(num1 / num2)
        else:
            print("Error: Division by zero")
    else:
        print("Invalid operation")


    print("------success math-----")