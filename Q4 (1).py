#Counting even and odd numbers from an integer

num=int(input("Enter Number : "))
count=0
add=0


while(num!=0):
    rem=num%10
    if(rem%2==0):
        count=count+1;
    else:
        add=add+1;
    num=num//10;

print("The even numbers in digits are : ",count)
print("The odd numbers in digits are : ",add)        



