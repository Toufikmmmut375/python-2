def show_balance(balance):
    print(f"your balance is : {balance:.2f} rs ")

def deposite():
    amount = float(input("Enter the amount you want to deposite : "))
    if amount < 0 :
        print("that's not a valid amount ! ")
        return 0

    else:
        return amount


def withdraw(balance):
    amount = float(input("Enter the amount you want to withdraw "))

    if amount > balance:
        print("Insufficient Balance")
        print(f"you have a balance of {balance} rs ")
        return 0 # if else mai return krna padta hai hamesha( tip )

    elif amount < 0:
       print("Amount should be greater than zero ")
       return 0

    else:
        return amount





def main():
    balance = 0
    is_running = True
    while is_running:
        print("*********************************************")
        print("Welome to International Banking System : ")
        print("*********************************************")

        print("1. Show Balance")
        print("2. Deposite ")
        print("3. Withdraw")
        print("4. Exit")
        print("*********************************************")
        

        choice = int(input("Enter a choice between (1-4) : "))
        if choice > 4 :
            print("*********************************************")
            print("Invalid Selection ! ")
            print("*********************************************")


        elif choice == 1:
            show_balance(balance)    
        elif choice==2:
            balance += deposite()  # ****
        elif choice == 3 :
            balance -= withdraw(balance)   
        elif choice == 4 :
            is_running = False
    print("*********************************************")
    print("Thank you ! Visit Agian... ")
    print("*********************************************")


if __name__ == "__main__":
   main()
# the balance and isrunning variable is valid inside the main function only now
