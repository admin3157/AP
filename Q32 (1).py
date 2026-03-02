while(True):
    print("<-----Menu Driven----->")
    print("1.Sum Of Digits(Floating Number)")
    print("2.Count Number Of Digits(Ignore Decimal Point)")
    print("3.Count Number Of Digits Before And After(Decimal Point)")
    print("4.Reverse The Digits(Ignore Decimal Point)")
    print("5.Largest Digit(Floating Number)")
    print("6.Smallest Digit(Floating Number)")
    print("7.Count Even And Odd(Ignore Decimal Point)")
    print("8.Remove Decimal Point")
    print("9.Plaindrome(Ignore Decimal Point)")
    print("10.Exit")
    num=input("Enter Floating Number : ")
    choice=int(input("Enter Choice (1-10) : "))

    if choice==1:
        num=num.replace(".","")
        num=num.replace("-","")
        num=int(num)
        sum=0
        while(num!=0):
            rem=num%10
            sum=sum+rem
            num=num//10
        print("The Sum Of Digits is : ",sum)

    elif choice==2:
        num=num.replace(".","")
        num=num.replace("-","")
        count=len(num)
        print("The Number Of Digits : ",count)

    elif choice==3:
        before=0
        after=0
        num=num.replace("-","")
        decimal=False
        for ch in num:
            if ch==".":
                decimal=True
            else:
                if decimal==False:
                    before=before+1
                else:
                    after=after+1
        print("The Digits Before Decimal : ",before)
        print("The Digits After Decimal : ",after)

    elif choice==4:
        num=num.replace(".","")
        num=num.replace("-","")
        num=int(num)
        rev=0
        while(num!=0):
            rem=num%10
            rev=(rev*10)+rem
            num=num//10
        print("The Reverse Of The Number Is : ",rev)

    elif choice==5:
         num=num.replace(".","")
         num=num.replace("-","")
         num=int(num)
         largest=0
         while(num!=0):
             rem=num%10
             if(rem>largest):
                 largest=rem
             num=num//10   
         print("The Largest Digit Of Number Is : ",largest)

    elif choice==6:
         num=num.replace(".","")
         num=num.replace("-","")
         num=int(num)
         smallest=9
         while(num!=0):
             rem=num%10
             if(rem<smallest):
                 smallest=rem
             num=num//10   
         print("The Smallest Digit Of Number Is : ",smallest)

    elif choice==7:
         num=num.replace(".","")
         num=num.replace("-","")
         num=int(num)
         count=0
         add=0
         while(num!=0):
             rem=num%10
             if(rem%2==0):
                 count=count+1
             else:
                 add=add+1
             num=num//10
         print("The Even Numbers are : ",count)
         print("The Odd Numbers are : ",add)

    elif choice==8:
         new_num=num.replace(".","")
         print("The Number Without Decimal is : ",new_num)

    elif choice==9:
        num=num.replace(".","")
        num=num.replace("-","")
        num=int(num)
        copy=num
        rev=0
        while(num!=0):
            rem=num%10
            rev=(rev*10)+rem
            num=num//10
        if(rev==copy):
            print(rev,"is a Palindrom Number")
        else:
            print(rev,"is not a Palindrom Number")

    elif choice==10:
        print("Thank you for using the menu")

    else:
        print("Enter a valid choice!!!")