while(True):
    print("<-----Menu Driven----->")
    print("1.The Sum Of Digits")
    print("2.The Product Of Digits")
    print("3.Count Number Of Digits")
    print("4.Reverse Integer")
    print("5.Check Palindrom Number")
    print("6.Find Largest Digit")
    print("7.Find Smallest Digit")
    print("8.Count Even Odd")
    print("9.Armstrong Number")
    print("10.Exit")
    num=int(input("Enter Number : "))
    choice=int(input("Enter Choice (0-10) : "))

    if choice==1:
        sum=0
        while(num!=0):
            rem=num%10
            sum=sum+rem
            num=num//10
        print("The Sum of Digits is ",sum)

    elif choice==2:
        product=1
        while(num!=0):
            rem=num%10
            product=product*rem
            num=num//10
        print("The Product of Digits is ",product)

    elif choice==3:
        count=0
        while(num!=0):
            rem=num%10
            count=count+1
            num=num//10
        print("The Count of Digits is ",count)

    elif choice==4:
        rev=0
        while(num!=0):
            rem=num%10
            rev=(rev*10)+rem
            num=num//10
        print("The Reverse of Number is ",rev)

    elif choice==5:
        rev=0
        copy=num
        while(num!=0):
            rem=num%10
            rev=(rev*10)+rem
            num=num//10
        if(rev==copy):
            print(copy,"is a palindrom number")
        else:
            print(copy,"is not a palindrom number")

    elif choice==6:
        largest=0
        while(num!=0):
            rem=num%10
            if(rem>largest):
                largest=rem
            num=num//10
        print("The Largest Digit in Number is ",largest)

    elif choice==7:
        smallest=9
        while(num!=0):
            rem=num%10
            if(rem<smallest):
                smallest=rem
            num=num//10
        print("The Smallest Digit in Number is ",smallest)

    elif choice==8:
        count=0
        add=0
        while(num!=0):
            rem=num%10
            if(rem%2==0):
                count=count+1
            else:
                add=add+1
            num=num//10
        print("The Even Digits in Number is ",count)
        print("The Odd Digits in Number is ",add)

    elif choice==9:
        sum=0
        count=0
        copy=num
        while(num!=0):
            num=num//10
            count=count+1
            
        num=copy
        while(num!=0):
            rem=num%10
            sum=sum+(rem**count)
            num=num//10

        if(sum==copy):
            print(copy,"is an armstrong number")
        else:
            print(copy,"is not an armstrong number")

    elif choice==10:
        print("Thank you for using the menu !!!")

    else:
        print("Enter a valid choice !!!")