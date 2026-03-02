# Sum of digits of floating number

num = input("Enter Number : ")
num=num.replace(".","")
num=int(num)
sum = 0

while(num!=0):
    rem=num%10;
    sum=sum+rem;
    num=num//10;

print("The sum of digits :", sum)

