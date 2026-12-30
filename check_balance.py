import create_account
def check_balance():    
    try: 
        check=int(input("Enter Account No. -- "))
        if check in create_account.data:
            print(f"Current balance -- {create_account.data[check]["balance"]} Rupees")
        else:
            print("Account Not Found")
    except ValueError: 
        print("Invalid Input")