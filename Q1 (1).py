num = int(input("Enter a number : "))
count = 0
copy = num
while (num != 0):
    num = num // 10
    count = count + 1

num = copy
sum = 0
while (num != 0):
    rem = num % 10
    sum = sum + (rem ** count)
    num = num // 10

if (sum == copy):
    print(copy, "is an Armstrong number")
else:
    print(copy, "is not an Armstrong number")
