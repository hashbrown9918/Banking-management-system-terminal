import create_account 
import deposit

def main():
    while True:
        print("=====BANK=====")
        print("1. Register for an account")
        print("2. Deposit money")
        print("3. withdraw money")
        print("4. Check your balance")
        print("5. Transaction History")
        print("6. Exit")
        choice=int(input("Enter a choice to proceed -- "))
        if choice==1:
            create_account.create_account()
            
        elif choice==2:
            deposit.deposit()
            pass
        elif choice==3:
            #withdraw()
            pass
        elif choice==4:
            #check_balance
            pass
        elif choice==5:
            #history
            pass
        elif choice==6:
            #exit
            print("Thank you for banking with us")
            break
        else: 
            print("Invalid choice. please check the menu and try again")

main()