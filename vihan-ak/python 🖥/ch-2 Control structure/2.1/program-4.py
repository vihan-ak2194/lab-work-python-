a=int(input("enter first number : "))
b=int(input("enter second number : "))
c=int(input("enter third number : "))

if a>b and a>c:
      print(f"\n{a} is the greatest number in the following")

elif b>a and b>c:
      print(f"\n{b} is the greatest number in the following") 

elif a==b and a==c:
      print(f"\n{a,b,c} all are the greatest number in the following")

else:
    print(f"\n{c} is the greatest number in the following ")
