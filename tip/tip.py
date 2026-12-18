bill = float(input("Enter the bill amount: $ "))
tip_percentage = float(input("Enter the tip percentage : "))
tip_amount = bill * (tip_percentage / 100)
print(f"The tip amount is ${tip_amount: .2f}")

