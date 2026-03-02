string=input("Enter String : ")

for ch in string:
    if string.count(ch)==1:
        print("First non repeating character ",ch)
        break
    else:
        print("There is no repeating character")
        break
        
