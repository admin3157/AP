#Check which is the largest and smallest digit in number

num=int(input("Enter Number : "))

largest=0
smallest=9

while(num!=0):
    rem=num%10
    if(rem>largest):
        largest=rem
        
    if(rem<smallest):
        smallest=rem
       
    num=num//10

print("The largest digit in the number : ",largest)
print("The smallest digit in the number : ",smallest)


