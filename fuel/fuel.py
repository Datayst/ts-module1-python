try :
    Fraction = input("Enter your fraction: ")
    numerator, denominator = Fraction.split("/")
    numerator = int(numerator)
    denominator = int(denominator)
    percentage = (numerator / denominator) * 100

    if percentage <= 1:
       print ("E")
    elif percentage >= 99:
       print ("F")
    else:
       print (f"{percentage}%")

except (ValueError) :
    print("Invalid input")
except (ZeroDivisionError) :
    print("Denominator cannot be zero")    

