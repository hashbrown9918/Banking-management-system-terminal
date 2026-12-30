import create_account
def transaction_history():    
    try: 
        check=int(input("Enter Account No. -- "))
        if check in create_account.data:
            print(f"transaction history -- {create_account.data[check]["history"]}")
        else:
            print("Account Not Found")
    except ValueError: 
        print("Invalid Input")