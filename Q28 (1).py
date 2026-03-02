sentence=input("Enter String : ")

word=""
longest=""

for ch in sentence:
    if ch!=" ":
        word=word+ch
    else:
        if len(word)>len(longest):
            longest=word
        word=""

if len(word)>len(longest):
    longest=word

print("The longest word is : ",longest)