#Create individual function for each operation
def menu():
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Remainder")
    print("6. Power")
    print("7. Root")

def sum(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "Not Divisible by zero"
    return a/b
def mod(a,b):
    if b==0:
        return "Not Divisible by zero"
    return a%b
def power(a,b):
    return a**b
def root(a,b=0.5):
    return a**b
while True:
    menu()
    a=float(input("Enter first value:"))
    b=float(input("Enter second value:"))
    choice=int(input("Enter your choice:"))
    if choice==1:
        print(sum(a,b))
    elif choice==2:
        print(sub(a,b))
    elif choice==3:
        print(mul(a,b))
    elif choice==4:
        print(div(a,b))
    elif choice==5:
        print(mod(a,b))
    elif choice==6:
        print(power(a,b))
    elif choice==7:
        print(root(a,b))
    else:
        print("Invalid choice")
        break