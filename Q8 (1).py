total_days=int(input("Enter Total Days : "))

years=total_days//365
remain_days=total_days%365

months=remain_days//30
days=remain_days%30

print("Years : ",years)
print("Months : ",months)
print("Days : ",days)
