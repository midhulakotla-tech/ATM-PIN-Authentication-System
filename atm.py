count = 3

while count > 0:

    pin = input("Enter your 4 digit ATM PIN: ")

    while len(pin) != 4:
        print("Invalid input. PIN must be exactly 4 digits.")
        pin = input("Enter your 4 digit ATM PIN: ")

    if pin == "1234":
        print("PIN validation successful")
        break

    else:
        count -= 1
        print("Wrong PIN. Attempts left:", count)

else:
    print("Your ATM card is blocked for 24 hours")
