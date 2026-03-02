base=int(input("Enter Base : "))
expo=int(input("Enter Exponent : "))

result=1
i=0

while i<expo:
    result=result*base
    i=i+1

print("Result : ",result)
