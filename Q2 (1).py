num=int(input("Enter Number : "));

copy=num;
rev=0

while(num!=0):
    rem=num%10;
    rev=(rev*10)+rem;
    num=num//10;

if(copy==rev):
    print(copy,"is a palindromic number");
else:
    print(copy,"is not a palindromic number");    
