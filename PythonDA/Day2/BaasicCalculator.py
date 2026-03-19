num1=int(input("Enter Any Number:"))
num2=int(input("Enter Another Number:"))
operation = input("Enter operation (+,-,*,/): ")
if operation == "+":
    print("result :",num1+num2)
elif operation == "-":
    print("result :",num1-num2)
elif operation == "*":
    print("result :",num1*num2)
elif operation == "/":
    if num2 != 0:
        print("result :",num1/num2)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation. Please enter +, -, *, or /.")