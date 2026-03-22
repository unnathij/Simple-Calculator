choice="yes"
while (choice=="yes"):
    a=int(input("Enter the first number:"))
    b=int(input("Enter the second number:"))
    operator=input("Enter the operator (+, -, *, /) : ")
    if (operator=='+'):
        print(a,operator,b,'=',a+b)
    elif (operator=='-'):
        print(a,operator,b,'=',a-b)
    elif (operator=='*'):
        print(a,operator,b,'=',a*b)
    elif (operator=='/'):
        if (b==0):
            print("can't divide by zero!!")
            break
        else:
            print(a,operator,b,'=',a/b)
    else:
        print("Invalid Operator")
    choice=input("Do you want to perform another operation? (yes/no): ")

        
