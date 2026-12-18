greeting = input ("Greeting : ")
greeting = greeting.lower().lstrip()

if greeting.startswith ("hello"):
    amount = '$0'
elif greeting.startswith ("h"):
    amount = '$20'
else:
    amount = '$100'

print(amount)