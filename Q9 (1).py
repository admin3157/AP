limit=int(input("Enter limit : "))

i=0
a=0
b=1

while(i<limit):
    print(a,end=' ')
    c=a+b
    a=b
    b=c
    i=i+1
