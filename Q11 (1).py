account_created=False

while(True):
    print("Menu Driven")
    print("1.Create a bank account")
    print("2.Deposit amount")
    print("3.Withdraw amount")
    print("4.Display amount")
    print("5.Exit")
    choice=int(input("Enter your choice(1-5) : "))

    if choice==1:
        name=input("Enter account holder name : ")
        acc_no=int(input("Enter account number : "))
        balance=float(input("Enter initial balance : "))
        account_created=True
        print("Account created successfully")

    elif choice==2:
        if account_created:
            deposit=float(input("Enter deposit amount : "))
            balance=balance+deposit
            print("Amount deposited successfully")
        else:
            print("Please create account first")

    elif choice==3:
        if account_created:
            withdraw=float(input("Enter withdrawal amount : "))
            if balance<withdraw:
                print("Insufficient balance!!!!")
            else:
                balance=balance-withdraw
                print("Withdrawal successfull")
        else:
            print("Please create account first")

    elif choice==4:
            if account_created:
                print("The current balance is : ",balance)
            else:
                print("Please create account first")

    elif choice==5:
        print("Thank you!!! for using the bank system")
        break

    else:
        print("Enter valid choice!!!")
                    
                    
                    
                
            
            
