while True:
    number1=float(input("enter the first number:"))
    number2=float(input("enter the second number:"))
    print(number1+number2)
    print("select the operation you to perform")
    print("1.addition")
    print("2.subtraction")
    print("3.multiplication")
    print("4.division")
    print("5.exit")
    choice=int(input("enter your choice(1/2/3/4/5):"))
    if choice==5:
        print("exiting the calculator good bye")
        break
    elif choice==1:
        result=number1+number2
        print("the addition of given two number is:",result)
    elif choice==2:
        result=number1-number2
        print("the subtraction of given two number:",result)
    elif choice==3:
        result=number1*number2
        print("the multiplication of given two number:",result)
    elif choice==4:
         if number2==0:
             number2=float(input("enter again second number:"))
             result=number1/number2
             print("the division of two numbers is:",result)
         else:
             result=number1/number2
             print("the division of two number is:",result)
    else:
        print("invalid choice")