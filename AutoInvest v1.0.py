import random

def invest():
    print("AutoInvest v1.0.0")
    balance = float(input("Enter your balance: "))
    start2 = input("Start investing? (Press Enter to continue or type 'exit' to quit): ")
    if start2 != "":
        print("Program Exited")
        return
    investmarketech = random.randint(0, 25)
    investmarketech2 = random.randint(75, 100)
    amount = float(input("Enter amount: "))
    if amount > balance:
        print("Market Transfer Failed")
        exit()
    chance = random.randint(investmarketech, investmarketech2)
    clientauto = random.randint(1, 100)
    if clientauto == chance:
        print("Investment Successful")
        print("You have earned: ", amount * 1.7, "USD Now")
        print("Balance: ", balance + (amount * 1.7), "USD")
    else:
        print("Investment Failed")
        print("You have lost: ", amount / 2, "USD Now")
        print("Balance: ", balance - (amount / 2), "USD")

start = input("Press Enter to start the program...")
if start == "":
    invest()
else:
    print("Program Exited")
        
        
