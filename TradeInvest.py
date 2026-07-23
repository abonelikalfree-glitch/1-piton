#Made By Dubleblater2790TR
#Phyton


import os
import random
import time
import threading

balance = 0.0
debt = 0.0
SNSvalue = 12.82
GALvalue = 24.29
RICvalue = 35.13
NUKvalue = 19.22
DBAvalue = 9.88
MINvalue = 10.11
BTCvalue = 30980.9
ZRTvalue = 98090.24
VDCvalue = 92030.50
MBCvalue = 4309.45
CSCvalue = 97090.18
OMTvalue = 3986.82
active_market_change = "No market change "
SNSstock = 0.0
GALstock = 0.0
RICstock = 0.0
NUKstock = 0.0
DBAstock = 0.0
MINstock = 0.0
BTCquant = 0.0
ZRTquant = 0.0
VDCquant = 0.0
MBCquant = 0.0
CSCquant = 0.0
OMTquant = 0.0

print("DISCLAİMER:This program is made for fun and doesnt interfee with any buisness and also i dont know much abt phyton so there is so much if else chains")

def BankView():
    print("BankView ")
    print("_____________________________")
    print("Balance:" + str(balance))
    print("_____________________________")
    print("Debt:" + str(debt))
    print("_____________________________")
    print("Stocks and Crypto")
    print("_____________________________")
    print("SNS |" + str(SNSstock))
    print("GAL |" + str(GALstock))
    print("RIC |" + str(RICstock))
    print("DBA |" + str(DBAstock))
    print("MIN |" + str(MINstock))
    print("_____________________________")
    print("BTC |" + str(BTCquant))
    print("ZRT |" + str(ZRTquant))
    print("VDC |" + str(VDCquant))
    print("MBC |" + str(MBCquant))
    print("CSC |" + str(CSCquant))
    print("OMT |" + str(OMTquant))
    print("_____________________________")
    exitbw = input("Press Enter to exit BankView: ")
    if exitbw == "":
        os.system('cls' if os.name == 'nt' else 'clear')
        main_menu()
    


def Market():
    global SNSvalue, GALvalue, RICvalue, NUKvalue, DBAvalue, MINvalue
    print("Connecting ... Press Ctrl+C if you want to go back ")
    time.sleep(2)
    
    try:
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Market")
            print("_____________________________")
            print(f"SNS | Starneo Studios | {SNSvalue:.2f} USD")
            print(f"GAL | Galaxy Tech LCC | {GALvalue:.2f} USD")
            print(f"RIC | Radiatium  Inc. | {RICvalue:.2f} USD")
            print(f"NUK |      Nuuks      | {NUKvalue:.2f} USD")
            print(f"DBA |  Dubleb   Auto  | {DBAvalue:.2f} USD")
            print(f"MIN |  Mintel   Tech  | {MINvalue:.2f} USD")
            print("_____________________________")
            time.sleep(1) 
    except KeyboardInterrupt:
        # Kullanıcı CTRL+C yaptığında burası çalışır
        os.system('cls' if os.name == 'nt' else 'clear')
        main_menu()

def Cryptocurrency():
    global BTCvalue, ZRTvalue, VDCvalue, MBCvalue, CSCvalue, OMTvalue
    print("Connecting ... Press Ctrl+C if you want to go back")
    time.sleep(2)
    
    try:
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Cryptocurrency (Canlı Veri)")
            print("_____________________________")
            print(f"BTC |  Bitcoin | {BTCvalue:.2f} USD")
            print(f"ZRT | Zortcoin | {ZRTvalue:.2f} USD")
            print(f"VDC | Vadaproc | {VDCvalue:.2f} USD")
            print(f"MBC | mibomboc | {MBCvalue:.2f} USD")
            print(f"CSC | cs2coins | {CSCvalue:.2f} USD")
            print(f"OMT | osmantuş | {OMTvalue:.2f} USD")
            print("_____________________________")
            time.sleep(1) 
    except KeyboardInterrupt:
      
        os.system('cls' if os.name == 'nt' else 'clear')
        main_menu()


def MarketInvester():
    global balance, debt, SNSstock, GALstock, RICstock, NUKstock, DBAstock, MINstock
    print("Market Invester")
    print("_____________________________")
    print("1. Invest in SNS")
    print("2. Invest in GAL")
    print("3. Invest in RIC")
    print("4. Invest in NUK")
    print("5. Invest in DBA")
    print("6. Invest in MIN")
    print("_____________________________")
    selcm = input("Select a market to invest in (1-6): ")
    if selcm == "1":
        quantity = float(input("Enter quantity to invest in SNS: "))
        amount = quantity * SNSvalue
        if amount > balance:
            print("Market Transfer Successful")
            debt += amount
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            print("You have a debt of: ", debt, "USD Now")
            SNSstock += quantity
            exitmt = input("Press Enter to exit: ")
            if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
        else:
            print("Market Transfer Successful")
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            balance -= amount
        SNSstock += quantity
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
        
    elif selcm == "2":
        quantity = float(input("Enter quantity to invest in GAL: "))
        amount = quantity * GALvalue
        if amount > balance:
            print("Market Transfer Successful")
            debt += amount
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            print("You have a debt of: ", debt, "USD Now")
            exitmt = input("Press Enter to exit: ")
            GALstock += quantity
            if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
        else:
            print("Market Transfer Successful")
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            balance -= amount
        GALstock += quantity
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    elif selcm == "3":
        quantity = float(input("Enter quantity to invest in RIC: "))
        amount = quantity * RICvalue
        if amount > balance:
            print("Market Transfer Successful")
            debt += amount
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            print("You have a debt of: ", debt, "USD Now")
            RICstock += quantity
            exitmt = input("Press Enter to exit: ")
            if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
        else:
            print("Market Transfer Successful")
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            balance -= amount
        RICstock += quantity
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    elif selcm == "4":
        quantity = float(input("Enter quantity to invest in NUK: "))
        amount = quantity * NUKvalue
        if amount > balance:
            print("Market Transfer Successful")
            debt += amount
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            print("You have a debt of: ", debt, "USD Now")
            NUKstock += quantity
            exitmt = input("Press Enter to exit: ")
            if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
        else:
            print("Market Transfer Successful")
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            balance -= amount
        NUKstock += quantity
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    elif selcm == "5":
        quantity = float(input("Enter quantity to invest in DBA: "))
        amount = quantity * DBAvalue
        if amount > balance:
            print("Market Transfer Successful")
            debt += amount
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            print("You have a debt of: ", debt, "USD Now")
            DBAstock += quantity
            exitmt = input("Press Enter to exit: ")
        if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
        else:
            print("Market Transfer Successful")
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            balance -= amount
        DBAstock += quantity
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    elif selcm == "6":
        quantity = float(input("Enter quantity to invest in MIN: "))
        amount = quantity * MINvalue
        if amount > balance:
            print("Market Transfer Successful")
            debt += amount
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            print("You have a debt of: ", debt, "USD Now")
            MINstock += quantity
            exitmt = input("Press Enter to exit: ")
        if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
        else:
            print("Market Transfer Successful")
            print("You have invested: ", amount, "USD Now")
            print("Balance: ", balance - amount, "USD")
            balance -= amount
        MINstock += quantity
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    else:
        print("Invalid market selection.")
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()


def AutoInvest():
    global balance, debt, SNSstock, GALstock, RICstock, NUKstock, DBAstock, MINstock
    print("AutoInvest v1.0.0")
    print("Disclaimer:This Program is not clever and it is not a good investment tool. It is just a random number generator. Use it at your own risk.")
    print("_____________________________")
    print("1. Invest in SNS")
    print("2. Invest in GAL")
    print("3. Invest in RIC")
    print("4. Invest in NUK")
    print("5. Invest in DBA")
    print("6. Invest in MIN")
    print("____________________________")
    selct = input("Select a market to invest in (1-6): ")
    amount = random.randint(1, max(1, int(balance)))
    quantity = float(amount)
    if selct == "1":
        price = SNSvalue
        stock = "SNS"
        quantity = float(amount)
        selcm =selct
        MarketInvester()
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Invested in SNS")
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    elif selct == "2":
        price = GALvalue
        stock = "GAL"
        quantity = float(amount)
        selcm =selct
        MarketInvester()
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Invested in GAL")
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    elif selct == "3":
        price = RICvalue
        stock = "RIC"
        quantity = float(amount)
        selcm =selct
        MarketInvester()
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Invested in RIC")
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    elif selct == "4":
        price = NUKvalue
        stock = "NUK"
        quantity = float(amount)
        selcm =selct
        MarketInvester()
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Invested in NUK")
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    elif selct == "5":
        price = DBAvalue
        stock = "DBA"
        quantity = float(amount)
        selcm =selct
        MarketInvester()
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Invested in DBA")
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    elif selct == "6":
        price = MINvalue
        stock = "MIN"
        quantity = float(amount)
        selcm =selct
        MarketInvester()
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Invested in MIN")
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    else:
        print("Invalid selection for AutoInvest.")
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
        return
    #bro that took LONG LONG LOOOOOONG.

    amount_spent = quantity * price
    if amount_spent > balance:
        debt += amount_spent
        print("Market Transfer Successful")
        print("You have invested: ", amount_spent, "USD Now")
        print("Balance: ", balance - amount_spent, "USD")
        print("You have a debt of: ", debt, "USD Now")
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()
    else:
        print("Market Transfer Successful")
        print("You have invested: ", amount_spent, "USD Now")
        print("Balance: ", balance - amount_spent, "USD")
        balance -= amount_spent
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu() 

    if stock == "SNS":
        SNSstock += quantity
    elif stock == "GAL":
        GALstock += quantity
    elif stock == "RIC":
        RICstock += quantity
    elif stock == "NUK":
        NUKstock += quantity
    elif stock == "DBA":
        DBAstock += quantity
    elif stock == "MIN":
        MINstock += quantity
    os.system('cls' if os.name == 'nt' else 'clear')
    main_menu()

def BuyCryptocurrency():
    global balance, debt, BTCquant, ZRTquant, VDCquant, MBCquant, CSCquant, OMTquant
    print("Buy Cryptocurrency")
    print("_____________________________")
    print("1. BTC |  Bitcoin | " + str(BTCvalue) + " USD")
    print("2. ZRT | Zortcoin | " + str(ZRTvalue) + " USD")
    print("3. VDC | Vadaproc | " + str(VDCvalue) + " USD")
    print("4. MBC | mibomboc | " + str(MBCvalue) + " USD")
    print("5. CSC | cs2coins | " + str(CSCvalue) + " USD")
    print("6. OMT | osmantuş | " + str(OMTvalue) + " USD")
    selccc = input("Select a cryptocurrency to buy (1-6): ")
    quantitycc = float(input("Enter quantity to buy: "))

    if selccc == "1":
        price = BTCvalue
        token = "BTC"
    elif selccc == "2":
        price = ZRTvalue
        token = "ZRT"
    elif selccc == "3":
        price = VDCvalue
        token = "VDC"
    elif selccc == "4":
        price = MBCvalue
        token = "MBC"
    elif selccc == "5":
        price = CSCvalue
        token = "CSC"
    elif selccc == "6":
        price = OMTvalue
        token = "OMT"
    else:
        print("Invalid selection.")
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
            os.system('cls' if os.name == 'nt' else 'clear')
            main_menu()
        return

    amountcc = quantitycc * price
    if amountcc > balance:
        print("Crypto Transfer Successful")
        debt += amountcc
        print("You have bought: ", amountcc, "USD Now")
        print("Balance: ", balance - amountcc, "USD")
        print("You have a debt of: ", debt, "USD Now")
    else:
        print("Crypto Transfer Successful")
        print("You have invested: ", amountcc, "USD Now")
        print("Balance: ", balance - amountcc, "USD")
        balance -= amountcc

    if token == "BTC":
        BTCquant += quantitycc
    elif token == "ZRT":
        ZRTquant += quantitycc
    elif token == "VDC":
        VDCquant += quantitycc
    elif token == "MBC":
        MBCquant += quantitycc
    elif token == "CSC":
        CSCquant += quantitycc
    elif token == "OMT":
        OMTquant += quantitycc

    exitmt = input("Press Enter to exit: ")
    if exitmt == "":
        os.system('cls' if os.name == 'nt' else 'clear')
        main_menu()

def sellmc():
    global balance, debt, SNSstock, GALstock, RICstock, NUKstock, DBAstock, MINstock
    global BTCquant, ZRTquant, VDCquant, MBCquant, CSCquant, OMTquant

    print("Available Items To Sell")
    print("_____________________________")
    print("1. SNS |" + str(SNSstock))
    print("2. GAL |" + str(GALstock))
    print("3. RIC |" + str(RICstock))
    print("4. DBA |" + str(DBAstock))
    print("5. MIN |" + str(MINstock))
    print("6. NUK |" + str(NUKstock))
    print("_____________________________")
    print("7. BTC |" + str(BTCquant))
    print("8. ZRT |" + str(ZRTquant))
    print("9. VDC |" + str(VDCquant))
    print("10. MBC |" + str(MBCquant))
    print("11. CSC |" + str(CSCquant))
    print("12. OMT |" + str(OMTquant))
    print("_____________________________")
    selcmd = input("Select Something to Sell (1-12): ")

    if selcmd == "1":
        asset = "SNS"
        price = SNSvalue
        available = SNSstock
    elif selcmd == "2":
        asset = "GAL"
        price = GALvalue
        available = GALstock
    elif selcmd == "3":
        asset = "RIC"
        price = RICvalue
        available = RICstock
    elif selcmd == "4":
        asset = "DBA"
        price = DBAvalue
        available = DBAstock
    elif selcmd == "5":
        asset = "MIN"
        price = MINvalue
        available = MINstock
    elif selcmd == "6":
        asset = "NUK"
        price = NUKvalue
        available = NUKstock
    elif selcmd == "7":
        asset = "BTC"
        price = BTCvalue
        available = BTCquant
    elif selcmd == "8":
        asset = "ZRT"
        price = ZRTvalue
        available = ZRTquant
    elif selcmd == "9":
        asset = "VDC"
        price = VDCvalue
        available = VDCquant
    elif selcmd == "10":
        asset = "MBC"
        price = MBCvalue
        available = MBCquant
    elif selcmd == "11":
        asset = "CSC"
        price = CSCvalue
        available = CSCquant
    elif selcmd == "12":
        asset = "OMT"
        price = OMTvalue
        available = OMTquant
    else:
        print("Invalid selection.")
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
            os.system('cls' if os.name == 'nt' else 'clear')
            main_menu()
        return

    quantity = float(input(f"Enter quantity of {asset} to sell: "))
    if quantity <= 0:
        print("Quantity must be greater than 0.")
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
            os.system('cls' if os.name == 'nt' else 'clear')
            main_menu()
        return

    if quantity > available:
        print("Insufficient holdings to sell.")
        exitmt = input("Press Enter to exit: ")
        if exitmt == "":
            os.system('cls' if os.name == 'nt' else 'clear')
            main_menu()
        return

    revenue = quantity * price
    if debt > 0:
        repayment = min(revenue, debt)
        debt -= repayment
        revenue -= repayment
        print(f"{repayment} USD of sale proceeds applied to debt.")

    balance += revenue

    if asset == "SNS":
        SNSstock -= quantity
    elif asset == "GAL":
        GALstock -= quantity
    elif asset == "RIC":
        RICstock -= quantity
    elif asset == "DBA":
        DBAstock -= quantity
    elif asset == "MIN":
        MINstock -= quantity
    elif asset == "NUK":
        NUKstock -= quantity
    elif asset == "BTC":
        BTCquant -= quantity
    elif asset == "ZRT":
        ZRTquant -= quantity
    elif asset == "VDC":
        VDCquant -= quantity
    elif asset == "MBC":
        MBCquant -= quantity
    elif asset == "CSC":
        CSCquant -= quantity
    elif asset == "OMT":
        OMTquant -= quantity

    print("Sale Successful")
    print(f"Sold {quantity} {asset} for {quantity * price} USD")
    print("New Balance:", balance, "USD")
    if debt > 0:
        print("Remaining Debt:", debt, "USD")
    else:
        print("Debt cleared")

    exitmt = input("Press Enter to exit: ")
    if exitmt == "":
        os.system('cls' if os.name == 'nt' else 'clear')
        main_menu()

def activemarket():
    
    global SNSvalue, GALvalue, RICvalue, DBAvalue, MINvalue, NUKvalue, BTCvalue, ZRTvalue, VDCvalue, MBCvalue, CSCvalue, OMTvalue, active_market_change

    def maybe_change_asset(name, current_value):
        rndact1 = random.randint(1, 12)
        if rndact1 != 1:
            return current_value, None

        rndact2 = random.randint(1, 2)
        rndact3 = random.uniform(0.12, 3.49)
        if rndact2 == 1:
            return current_value + rndact3, f"{name} price increased by {rndact3:.2f} USD"
        return current_value - rndact3, f"{name} price decreased by {rndact3:.2f} USD"

    while True:
        time.sleep(1)

        SNSvalue, change = maybe_change_asset("SNS", SNSvalue)
        if change: active_market_change = change

        GALvalue, change = maybe_change_asset("GAL", GALvalue)
        if change: active_market_change = change

        RICvalue, change = maybe_change_asset("RIC", RICvalue)
        if change: active_market_change = change

        
        DBAvalue, change = maybe_change_asset("DBA", DBAvalue)
        if change: active_market_change = change

        MINvalue, change = maybe_change_asset("MIN", MINvalue)
        if change: active_market_change = change

        NUKvalue, change = maybe_change_asset("NUK", NUKvalue)
        if change: active_market_change = change

        BTCvalue, change = maybe_change_asset("BTC", BTCvalue)
        if change: active_market_change = change

        ZRTvalue, change = maybe_change_asset("ZRT", ZRTvalue)
        if change: active_market_change = change

        VDCvalue, change = maybe_change_asset("VDC", VDCvalue)
        if change: active_market_change = change

        MBCvalue, change = maybe_change_asset("MBC", MBCvalue)
        if change: active_market_change = change

        CSCvalue, change = maybe_change_asset("CSC", CSCvalue)
        if change: active_market_change = change

        OMTvalue, change = maybe_change_asset("OMT", OMTvalue)
        if change: active_market_change = change
        #That took long.
def debugactivemarket():
    global SNSvalue, GALvalue, RICvalue, DBAMINvalue, NUKvalue, BTCvalue, ZRTvalue, VDCvalue, MBCvalue, CSCvalue, OMTvalue, active_market_change

    while True:
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')
        print("SNS | Starneo Studios | " + str(SNSvalue) + " USD")
        print("GAL | Galaxy Tech LCC | " + str(GALvalue) + " USD")
        print("RIC | Radiatium  Inc. | " + str(RICvalue) + " USD")
        print("NUK |      Nuuks      | " + str(NUKvalue) + " USD")
        print("DBA |  Dubleb   Auto  | " + str(DBAvalue) + " USD")
        print("MIN |  Mintel   Tech  | " + str(MINvalue) + " USD")
        print("BTC |  Bitcoin | " + str(BTCvalue) + " USD")
        print("ZRT | Zortcoin | " + str(ZRTvalue) + " USD")
        print("VDC | Vadaproc | " + str(VDCvalue) + " USD")
        print("MBC | mibomboc | " + str(MBCvalue) + " USD")
        print("CSC | cs2coins | " + str(CSCvalue) + " USD")
        print("OMT | osmantuş | " + str(OMTvalue) + " USD")
        print("Active Market Change:" + str(active_market_change))


def main_menu():
    print("=======   =======    ======    =======   ======  Invest")
    print("   =      =      =  =      =   =      =  =")
    print("   =      ======    ========   =      =  ======")
    print("   =      =      =  =      =   =      =  =")
    print("   =      =      =  =      =   ========  ====== ")
    print("1. BankView")
    print("2. Market")
    print("3. Cryptocurrency")
    print("4. Market Invester")
    print("5. Auto Invest")
    print("6. Buy Cryptocurrency")
    print("7. Sell Market&Crypto")
    selc = input("Select a tool (1-7): ")
    if selc == "1":
        os.system('cls' if os.name == 'nt' else 'clear')
        BankView()
    elif selc == "2":
        os.system('cls' if os.name == 'nt' else 'clear')
        Market()
    elif selc == "3":
        os.system('cls' if os.name == 'nt' else 'clear')
        Cryptocurrency()
    elif selc == "4":
        os.system('cls' if os.name == 'nt' else 'clear')
        MarketInvester()
    elif selc == "5":
        os.system('cls' if os.name == 'nt' else 'clear')
        AutoInvest()
    elif selc == "6":
        os.system('cls' if os.name == 'nt' else 'clear')
        BuyCryptocurrency()
    elif selc == "7":
        os.system('cls' if os.name == 'nt' else 'clear')
        sellmc()
    elif selc == "9C":
        os.system('cls' if os.name == 'nt' else 'clear')
        debugactivemarket()
    else:
        print("Invalid selection")
        exitai = input("Press Enter to exit: ")
        if exitai == "":
                os.system('cls' if os.name == 'nt' else 'clear')
                main_menu()




market_thread = threading.Thread(target=activemarket, daemon=True)
market_thread.start()


main_menu()
