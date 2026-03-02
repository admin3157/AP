string=input("Enter string : ")
count=1
result=""

for i in range(len(string)):
    if i<len(string)-1 and string[i]==string[i+1]:
        count=count+1
    else:
        result=result+string[i]+str(count)

print("Compressed string is : ",result)