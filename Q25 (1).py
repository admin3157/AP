string=input("Enter String : ")
result=""

for ch in string:
    if 'A'<=ch<='Z':
        result=result+chr(ord(ch)+32)
    elif 'a'<=ch<='z':
        result=result+chr(ord(ch)-32)
    else:
        result=result+ch

print("Toggled string : ",result)
