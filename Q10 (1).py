num1=int(input("Enter Number 1 : "))
num2=int(input("Enter Number 2 : "))
num3=int(input("Enter Number 3 : "))

if(num1>num2 and num1>num3):
    print(num1,"is maximum")
elif(num2>num1 and num2>num3):
    print(num2,"is maximum")
else:
    print(num3,"is maximum")

if(num1<num2 and num1<num3):
    print(num1,"is minimum")
elif(num2<num1 and num2<num3):
    print(num2,"is minimum")
else:
    print(num3,"is minimum")
    
