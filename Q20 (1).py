string=input("Enter String : ")
vowels=0
consonents=0
digits=0
special=0

for ch in string:
    if ch in "aeiouAEIOU":
        vowels=vowels+1
    elif (ch>='A' and ch<='Z') or (ch>='a' and ch<='z'):
        consonents=consonents+1
    elif ch>='0' and ch<='9':
        digits=digits+1
    else:
        special=special+1

print("Vowels : ",vowels)
print("Consonents : ",consonents)
print("Digits : ",digits)
print("Special : ",special)

    
