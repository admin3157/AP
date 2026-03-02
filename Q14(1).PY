
details_entered = False
total_bill = 0


OIL_CHANGE = 1500
WHEEL_ALIGNMENT = 1200
CAR_WASH = 500

while True:
    print("\n--- Garage Menu ---")
    print("1. Enter Customer and Vehicle Details")
    print("2. Add Oil Change Service")
    print("3. Add Wheel Alignment Service")
    print("4. Add Car Wash Service")
    print("5. Display Final Bill")
    print("6. Exit")

    choice = int(input("Enter your choice (1-6): "))

    match choice:
        case 1:
            customer_name = input("Enter customer name: ")
            vehicle_no = input("Enter vehicle number: ")
            vehicle_type = input("Enter vehicle type: ")
            details_entered = True
            print("Customer and vehicle details saved.")

        case 2:
            if details_entered:
                total_bill = total_bill + OIL_CHANGE
                print("Oil Change service added (₹1500).")
            else:
                print("Please enter customer details first.")

        case 3:
            if details_entered:
                total_bill = total_bill + WHEEL_ALIGNMENT
                print("Wheel Alignment service added (₹1200).")
            else:
                print("Please enter customer details first.")

        case 4:
            if details_entered:
                total_bill = total_bill + CAR_WASH
                print("Car Wash service added (₹500).")
            else:
                print("Please enter customer details first.")

        case 5:
            if details_entered:
                print("\n--- Final Bill ---")
                print("Customer Name:", customer_name)
                print("Vehicle Number:", vehicle_no)
                print("Vehicle Type:", vehicle_type)
                print("Total Amount: ₹", total_bill)
            else:
                print("Please enter customer details first.")

        case 6:
            print("Thank you for visiting the garage!")
            break

        case _:
            print("Invalid choice. Please try again.")