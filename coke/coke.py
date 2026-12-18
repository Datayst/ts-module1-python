drink_cost = 50
amount_owed = drink_cost

while amount_owed > 0:
    coin = int(input("insert coin: "))

    if coin ==25 or coin == 10 or coin == 5:
        amount_owed -= coin
    else :
        print("Invalid coin")
    print("Amount owed: ", amount_owed)
              
        