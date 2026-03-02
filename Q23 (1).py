string = input("Enter String : ")

freq = {}

for ch in string:
    if ch in freq:
        freq[ch] = freq[ch] + 1
    else:
        freq[ch] = 1

for key in freq:
    print(key, ":", freq[key])
