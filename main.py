from feature import *
print("welcome to our project!")        
print("~~MENU~~\n1.add\n2.sub\n3.mul\n4.div\n5.mod")
choice = int(input("enter your choice:"))
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
if choice == 1:
    print(ad(a,b))
elif choice == 2:
    print(sb(a,b))
elif choice == 3:
    print(ml(a,b))
elif choice == 4:
    print(dv(a,b))
elif choice == 5:
    print(md(a,b))