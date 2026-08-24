num1=int(input("Enter first number : "))
num2=int(input("Enter second number : "))
num3=int(input("Enter third number : "))
num4=int(input("Enter fourth number : "))

if num1>num2:
            if num1>num3:
                        if num1>num4:
                                    print(num1,"is max")

                        else:
                            print(num4,"is max")
            else:
                print(num3,"is max")
else:
    if num2>num3:
                        if num2>num4:
                                    print(num2,"is max")

                        else:
                            print(num4,"is max")
    else:
        print(num3,"is max")
    
