import random
def spin_row():
    symbols = ["🎵" , "🔨" , "🧲" , "🍔" , "🍉" , "🍒"]
    return [random.choice(symbols) for _ in range(3)]  # _ here is place holder like pass 

def print_row(row):
    print(" | ".join(row))  # 3 random symbol mai add kr raha hai yeh cheez
def get_pay_out(row , bet):
    if row[0] == row[1] == row[2]:
        if row[0]== "🎵":   # row[1] ya row[2] likhe same he mtlb hai as if all these are same wali condition lagi hui hai upr
            return bet * 3
        elif row[0] == "🔨":
            return bet * 5
        elif row[0] == "🧲":
            return bet * 7
        elif row[0]== "🍉":
            return bet * 10
        elif row [0] == "🍒":
            return bet * 20
    return 0    

    

def main():
    balance = 100

    print("**************************")
    print("Welcome to python slots : ")
    print("Symbols : 🎵 🔨 🧲  🍉 🍒")
    print("**************************")

    while balance > 0:
        print("___________________________________")
        print(f"your current balance : {balance} rs")
        print("___________________________________")

        bet = input("Enter your bet amount ")

        if not bet.isdigit():
            print("Enter a right amount ! ")
            continue # skip the current iteration and starts from the begging of while loop **** very necessary
            
        bet = int(bet)
        
        if bet < 0 :
            print("Amount should be greater than 0")
            continue

        if bet > balance :
            print("Insufficient balance : ")
            continue  
        balance -= bet

        row = spin_row()
    #   print(row)
        print("spinning... \n")
        print_row(row)    


        payout = get_pay_out(row,bet)

   



if __name__ == "__main__":
    main()


# not complete see from payout again