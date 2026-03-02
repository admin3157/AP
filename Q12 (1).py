register=False
fee=0

while(True):
    print("<-----Menu Driven----->")
    print("1. Register Patient ")
    print("2. Add Doctor Consultant Fee ")
    print("3. Add Medicine Charges ")
    print("4. Display Final Bill ")
    print("5. Exit ")
    choice=int(input("Enter your choice(1-5) : "))

    if choice==1:
        name=input("Enter Patient Name : ")
        age=int(input("Enter Age : "))
        register=True

    elif choice==2:
        if register:
            consult=int(input("Enter Consultation Fee : "))
            fee=fee+consult
            print("Consultation fee added successfully")
        else:
            print("Please register yourself")

    elif choice==3:
        if register:
            medicine=int(input("Enter Medicine Charges : "))
            fee=fee+medicine
            print("Medicine charges added successfully")
        else:
            print("Please register yourself")

    elif choice==4:
        if register:
            print(fee,"is the final bill")
        else:
            print("Please register yourself")

    elif choice==5:
        print("Thank you for registering yourself")
        break
    
    else:
        print("Enter valid choice!!!")
    
