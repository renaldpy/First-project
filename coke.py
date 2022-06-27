def main():
    Amm = 50
    print("Ammount due: ", Amm)
    coin = int(input("Insert coin: "))


#Validation Check
    while True:
        if coin % 5 != 0 or coin > 25:
            print("Ammount due: ", Amm)
            coin = int(input("Insert coin: "))
        else:
            break
    Amm = Amm - coin

#Loop thing and validation check
    while Amm >= 0:
        print("Ammount due: ", Amm)
        coin = int(input("Insert coin: "))
        while True:
            if coin % 5 != 0 or coin > 25:
                print("Ammount due: ", Amm)
                coin = int(input("Insert coin: "))
            else:
                break
        Amm = Amm - coin
        print("Ammount due: ", Amm)


    if Amm < 0:
        print("Change owed: ", str(Amm).removeprefix("-"))


main()
