def calculator():
    while True:
        print("SIMPLE CALCULATOR")
        print("1.Addition ")
        print("2.Substraction ")
        print("3.Multiplication ")
        print("4.Division ")

        choice=int(input("Enter choice(1/2/3/4): \t"))
        if choice>0 and choice<=4:

            num1=int(input("Enter First Number :\t"))
            num2=int(input("Enter Second Number :\t"))

            if choice==1:
                print(f"Addition of {num1} and {num2} is",num1+num2)
            elif choice==2:
                print(f"Substraction of {num1} and {num2} is",num1-num2)
            elif choice==3:
                print(f"Multiplication of {num1} and {num2} is",num1*num2)
            elif choice==4:
                if num2==0:
                    print("Zero Division Error")
                else:
                    print(f"Division of {num1} and {num2} is",num1/num2)
            break
        else:
            print("Invalid Choice, Please Try Again :")

calculator()
