# Menu-driven program for manual string deletion operations using loops

while True:
    string = input("Enter string: ")
    ch = input("Enter character to delete: ")

    string = string.lower()
    ch = string[:1].lower()
    print("1. Delete first occurrence")
    print("2. Delete last occurrence")
    print("3. Delete all occurrences")
    print("4. Delete occurrences in between (keep first and last)")
    print("5. Delete occurrences in first and last (keep in between).")
    print("6. Delete all occurances of even index")
    print("7. Delete all occurances of odd index")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    length = len(string)
    result = ""

    if choice == 1:
        found = False
        i = 0
        while i < length:
            if string[i] == ch and found == False:
                found = True
            else:
                result = result + string[i]
            i += 1
        print("Result:", result)

    elif choice == 2:
        i = 0
        found = False
        length1 = length - 1
        while length1 >= i:
            if string[length1] == ch and found == False:
                found = True
            else:
                result = string[length1] + result
            length1 -= 1
        print("Result:", result)

    elif choice == 3:
        i = 0
        while i < length:
            if string[i] != ch:
                result = result + string[i]
            i += 1
        print("Result:", result)

    elif choice == 4:
        first = -1
        last = -1
        i = 0
        while i < length:
            if string[i] == ch:
                if first == -1:
                    first = i
                last = i
            i += 1
        i = 0
        while i < length:
            if string[i] == ch and i != first and i != last:
                pass
            else:
                result = result + string[i]
            i += 1
        print("Result:", result)

    elif choice == 5:
        first = -1
        last = -1
        i = 0
        while i < length:
            if string[i] == ch:
                if first == -1:
                    first = i
                last = i
            i += 1
        i = 0
        while i < length:
            if string[i] == ch and i == first and i == last:
                pass
            else:
                result = result + string[i]
            i += 1
        print("Result:", result)

    elif choice == 6:
        i = 0
        while i < length:
            if string[i] == ch and i % 2 == 0:
                pass
            else:
                result = result + string[i]
            i = i + 1
        print(result)

    elif choice == 7:
        i = 0
        while i < length:
            if string[i] == ch and i % 2 != 0:
                pass
            else:
                result = result + string[i]
                print(result)
            i = i + 1
        print(result)

    elif choice == 8:
        break

    else:
        print("Invalid choice")
