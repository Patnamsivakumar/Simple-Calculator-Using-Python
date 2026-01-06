
def sum(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "Not divisible by Zero"
    return a/b
def mod(a,b):
    return a%b
def power(a,b):
    return a**b

a=int(input("Enter a value:"))
b=int(input("Enter b value:"))
char=input("Enter your operation(+,-,*,/,%,**):")
if char=='+':
    print(sum(a,b))
elif char=='-':
    print(sub(a,b))
elif char=='*':
    print(mul(a,b))
elif char=='/':
    print(div(a,b))
elif char=='%':
    print(mod(a,b))
elif char=='**':
    print(power(a,b))
else:
    print("Invalid character")