# Made By Dubleblater2790TR
# Python

import os

# Her hesabın şifresi ve cüzdan/varlık verileri tek bir yerde tutuluyor
accounts = {
    "Dubleblater2790TR": {
        "password": "12345",
        "balance": 9999999,
        "debt": 9999,
        "GALquant": 99999,
        "RICquant": 99999,
        "GACquant": 99999,
        "BTCquant": 99999,
        "title": "owner",
        "debugac": True,
    },
    "Minerkola": {
        "password": "test123",
        "balance": 99999,
        "debt": 9999,
        "GALquant": 999,
        "RICquant": 999,
        "GACquant": 999,
        "BTCquant": 999,
        "title": "special",
        "debugac": True,
    },
}

# Aktif giriş yapmış kullanıcıyı tutar (Başlangıçta kimse giriş yapmadı)
current_user = None

# Sabit Fiyatlar
GALvalue = 9
RICvalue = 10
GACvalue = 11
BTCvalue = 12


def Main():
    print(" ######    ######     ######   ######    ######  Market")
    print("#       #  #     #   #      #  #      #  #")
    print("#          #######   #######   #      #  ######")
    print("#       #  #     #   #      #  #      #  #")
    print(" ######    #       # #      #  ######    ######")
    print("_______________________________________________________")
    # Aktif kullanıcı varsa menüde gösterir
    if current_user:
        print(f" Active Account: {current_user}")
    else:
        print(" Active Account: Guest (Please Log in to save progress)")
    print("_______________________________________________________")
    print("                         Tools                         ")
    print("_______________________________________________________")
    print("| 1. Market Actions | Buy,View,Sell Your Investments  |")
    print("| 2. Bank Actions   | View Your Bank Account          |")
    print("| 3. Crypto Actions | Buy,View,Sell Your Cryptos      |")
    print("| 4. Authentication | Log in to Your CRADE account    |")
    print("_______________________________________________________")

    tolselc = input("| Select a Tool (1-4): ")

    if tolselc == "1":
        MarketAction()
    elif tolselc == "2":
        BankAction()
    elif tolselc == "3":
        CryptoAction()
    elif tolselc == "4":
        Auth()
    else:
        print("| Invalid Selection.")

    mainmen = input("| Press Enter To Retry: ")
    if mainmen == "":
        os.system("cls" if os.name == "nt" else "clear")
        Main()


def MarketAction():
    if current_user is None:
        print("Error: You must log in first!")
        return

    user_data = accounts[current_user]

    os.system("cls" if os.name == "nt" else "clear")
    print("_______________________________________________________")
    print("                        Market                         ")
    print("_______________________________________________________")
    print("| GAL | Galaxy LCC    |" + str(GALvalue) + "TRY")
    print("| RIC | Radiatium Inc |" + str(RICvalue) + "TRY")
    print("_______________________________________________________")
    print("                        Actions                        ")
    print("_______________________________________________________")
    print("| 1. Invest | Investing with actions stated by user   |")
    print("| 2. Sell   | Selling with actions stated by user     |")
    print("_______________________________________________________")

    actselc = input("| Select an Action (1-2):  ")
    if actselc == "1":
        print("_______________________________________________________")
        print("                        Invest                         ")
        print("_______________________________________________________")
        print("|1.| GAL | Galaxy LCC    |" + str(GALvalue) + "TRY")
        print("|2.| RIC | Radiatium Inc |" + str(RICvalue) + "TRY")
        print("_______________________________________________________")

        invselc = input("| Select something to invest (1-2):  ")
        if invselc == "1":
            quantity = int(input("| Enter quantity :"))
            amount = quantity * GALvalue
            if amount > user_data["balance"]:
                print("Asset Transfer Successful (Bought with Debt)")
                print("_______________________________________________________")
                user_data["debt"] += amount
                user_data["GALquant"] += quantity
            else:
                print("Asset Transfer Successful")
                print("_______________________________________________________")
                user_data["balance"] -= amount
                user_data["GALquant"] += quantity

            print("Asset Quantity: " + str(quantity))
            print("Asset Worth:" + str(amount) + "TRY")
            print("_______________________________________________________")
            print("Total Debt:" + str(user_data["debt"]) + "TRY")
            print("Total Balance:" + str(user_data["balance"]) + "TRY")
            print("_______________________________________________________")

        elif invselc == "2":
            quantity = int(input("| Enter quantity :"))
            amount = quantity * RICvalue
            if amount > user_data["balance"]:
                print("Asset Transfer Successful (Bought with Debt)")
                print("_______________________________________________________")
                user_data["debt"] += amount
                user_data["RICquant"] += quantity
            else:
                print("Asset Transfer Successful")
                print("_______________________________________________________")
                user_data["balance"] -= amount
                user_data["RICquant"] += quantity

            print("Asset Quantity: " + str(quantity))
            print("Asset Worth:" + str(amount) + "TRY")
            print("_______________________________________________________")
            print("Total Debt:" + str(user_data["debt"]) + "TRY")
            print("Total Balance:" + str(user_data["balance"]) + "TRY")
            print("_______________________________________________________")
        else:
            print("Invalid Selection")

    mainmen = input("| Press Enter To Go to menu: ")
    if mainmen == "":
        os.system("cls" if os.name == "nt" else "clear")
        Main()


def BankAction():
    if current_user is None:
        print("Error: You must log in first!")
        return

    user_data = accounts[current_user]

    os.system("cls" if os.name == "nt" else "clear")
    print("_______________________________________________________")
    print("                         Bank                          ")
    print("_______________________________________________________")
    print("| Total Balance: " + str(user_data["balance"]) + "TRY")
    print("| Total Debt:    " + str(user_data["debt"]) + "TRY")
    print("_______________________________________________________")
    print("                        Actions                        ")
    print("_______________________________________________________")
    print("| 1.|Pay Debt | Transfers Money to the Bank to pay debt")
    print("| 2.|View Assets | Shows you What assets do you have   ")
    print("_______________________________________________________")

    bnkselc = input("| Select an Action (1-2):  ")
    if bnkselc == "1":
        if user_data["balance"] < user_data["debt"]:
            print("You dont Have enough money to pay debt")
        else:
            user_data["balance"] -= user_data["debt"]
            user_data["debt"] = 0
            print("Erased Debt")
    else:
        print("_______________________________________________________")
        print("GAL |" + str(user_data["GALquant"]))
        print("RIC |" + str(user_data["RICquant"]))
        print("_______________________________________________________")

    mainmen = input("| Press Enter To Go to menu: ")
    if mainmen == "":
        os.system("cls" if os.name == "nt" else "clear")
        Main()


def CryptoAction():
    if current_user is None:
        print("Error: You must log in first!")
        return

    user_data = accounts[current_user]

    os.system("cls" if os.name == "nt" else "clear")
    print("_______________________________________________________")
    print("                        Crypto                         ")
    print("_______________________________________________________")
    print("| GAC | GalaxyCoin    |" + str(GACvalue) + "TRY")
    print("| BTC | Bitcoin       |" + str(BTCvalue) + "TRY")
    print("_______________________________________________________")
    print("                        Actions                        ")
    print("_______________________________________________________")
    print("| 1. Buy    | Buy with actions stated by user         |")
    print("| 2. Sell   | Selling with actions stated by user     |")
    print("_______________________________________________________")

    ccselc = input("| Select an Action (1-2):  ")
    if ccselc == "1":
        ccbuy = input("Enter Code of Item you want to buy(GAC,BTC eg.): ")
        ccquant = int(input("Enter quantity: "))

        if ccbuy == "GAC":
            amount = ccquant * GACvalue
            if amount > user_data["balance"]:
                user_data["debt"] += amount
            else:
                user_data["balance"] -= amount
            user_data["GACquant"] += ccquant
            print("Transfer Successful")

        elif ccbuy == "BTC":
            amount = ccquant * BTCvalue
            if amount > user_data["balance"]:
                user_data["debt"] += amount
            else:
                user_data["balance"] -= amount
            user_data["BTCquant"] += ccquant
            print("Transfer Successful")

    elif ccselc == "2":
        print("_______________________________________________________")
        print("GAC |" + str(user_data["GACquant"]))
        print("BTC |" + str(user_data["BTCquant"]))
        print("_______________________________________________________")
        ccsell = input("Write the code of asset you want to sell: ")

        if ccsell == "GAC":
            if user_data["GACquant"] == 0:
                print("No Asset Found.")
            else:
                ccqant = int(input("Enter number of assets to sell: "))
                if ccqant > user_data["GACquant"]:
                    print("You Dont have that many assets.")
                else:
                    user_data["GACquant"] -= ccqant
                    user_data["balance"] += ccqant * GACvalue
                    print("Success.")

        elif ccsell == "BTC":
            if user_data["BTCquant"] == 0:
                print("No Asset Found.")
            else:
                ccqant = int(input("Enter number of assets to sell: "))
                if ccqant > user_data["BTCquant"]:
                    print("You Dont have that many assets.")
                else:
                    user_data["BTCquant"] -= ccqant
                    user_data["balance"] += ccqant * BTCvalue
                    print("Success.")

    mainmen = input("| Press Enter To Go to menu: ")
    if mainmen == "":
        os.system("cls" if os.name == "nt" else "clear")
        Main()


def Auth():
    global current_user
    os.system("cls" if os.name == "nt" else "clear")
    print("_______________________________________________________")
    print("                     Authentication                    ")
    print("_______________________________________________________")
    print("| 1. Log in |Logs in with your account and syncs everything")
    print("| 2. Register |Makes a new account                         ")
    print("| 3. View Account                          ")
    print("_______________________________________________________")

    authsel = input("Select something (1-2): ")
    if authsel == "1":
        acname = input("Enter Your Name: ")
        if acname in accounts:
            passcode = input("Enter your password: ")
            if passcode == accounts[acname]["password"]:
                current_user = acname  # Aktif kullanıcıyı değiştiriyoruz
                print(f"Login Successful. Welcome {current_user}!")
            else:
                print("Wrong Password.")
        else:
            print("This account doesnt exist.")

    elif authsel == "2":
        new_name = input("Enter a new username: ")
        if new_name in accounts:
            print("This username is already taken.")
        else:
            new_pass = input("Enter a new password: ")
            accounts[new_name] = {
                "password": new_pass,
                "balance": 0, 
                "debt": 0,
                "GALquant": 0,
                "RICquant": 0,
                "GACquant": 0,
                "BTCquant": 0,
                "title":"member",
                "debugac":False,
            }
            print("Registration Successful! You can now log in.")
    elif authsel == "3":
      print("Account Name:"+ str({current_user}))
      print("Account info")
      print(accounts.get({current_user}))
    
    mainmen = input("| Press Enter To Go to menu: ")
    if mainmen == "":
        os.system("cls" if os.name == "nt" else "clear")
        Main()
    


# Programı Başlat
Main()