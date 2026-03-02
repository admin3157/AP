string=input("Enter String : ")
reverse=""

for ch in string:
    reverse=ch+reverse


if(reverse==string):
    print(string,"is a palindrom string")
else:
    print(string,"is not a palindrom string")
