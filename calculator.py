a=int(input("enter a first number"))
b=int(input("enter a second number"))
print("1.a+b")
print("2.a-b")
print("3.a*b")
print("4.a/b")
print("5.a%b")
choice=int(input("enter your choice"))
if choice==1:
    print("result =",a+b)
elif choice==2:
    print("result =",a-b)
elif choice==3:
    print("result =",a*b)
elif choice==4:
    print("result =",a/b)
elif choice==5:
    print("result =",a%b)
else:
    print("invalid choice")