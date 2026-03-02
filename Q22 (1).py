string=input("Enter String : ")
string1=""
string2=""
string3=""

for ch in string:
    if ((ch>='A' and ch<='Z') or (ch>='a' and ch<='z')) and (ch>='0' and ch<='9'):
        string1=string
        print(string1,"is a alphanumeric string")
        break
    elif ((ch>='A' and ch<='Z')or(ch>='a' and ch<='z')):
        string2=string
        print(string2,"is a alphabetic string")
        break
    elif (ch>='0' and ch<='9'):
        string3=string
        print(string3,"is a digit string")
        break
    else:
        print("Enter a valid thing")




        

    
        
