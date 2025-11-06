def Add(a,b):
    return a+b
def Sub(a,b):
    return a-b
def Mul(a,b):
    return a*b
def Div(a,b):
    return a/b
def Modu(a,b):
    return a%b

print("Select operation:")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
print("5.Modulus")
choice = int(input("Enter choice (1/2/3/4/5):"))

if choice == 1:
    a = int(input("Enter the first number:"))
    b = int(input("Enter the second number:"))
    result = Add(a,b)
    print(f"{a} + {b} = {result}")
elif choice == 2:
    a = int(input("Enter the first number:"))
    b = int(input("Enter the second number:"))
    result = Sub(a,b)
    print(f"{a} - {b} = {result}")
elif choice == 3:
    a = int(input("Enter the first number:"))
    b = int(input("Enter the second number:"))
    result = Mul(a,b)
    print(f"{a} * {b} = {result}")
elif choice == 4:
    a = int(input("Enter the first number:"))
    b = int(input("Enter the second number:"))
    result = Div(a,b)
    print(f"{a} / {b} = {result}")
elif choice == 5:
    a = int(input("Enter the first number:"))
    b = int(input("Enter the second number:"))
    result = Modu(a,b)
    print(f"{a} % {b} = {result}")
else:
    print("Not a valid number.")

