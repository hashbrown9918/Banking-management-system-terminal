import create_account
def withdraw():
    try:
        account_no_check=int(input("Enter Account no. -- "))
        if account_no_check in create_account.data:
            ask=int(input("Enter The Amount --  "))
            if ask<=0:
                print("Invalid Input")
            else:
                if ask<=create_account.data[account_no_check]["balance"] :
                    create_account.data[account_no_check]["balance"]=create_account.data[account_no_check]["balance"]-ask
                    create_account.data[account_no_check]["history"].append(ask*-1)
                    print(f"Amount withdrwal -- {ask} Rupees")
                    print(f"Total balance -- {create_account.data[account_no_check]["balance"]} Rupees ")
                    print("Thank you for banking with us ")
                elif ask>create_account.data[account_no_check]["balance"]:
                    print("Insufficient balance")
        else:
            print("Account Not Found")

    except ValueError:
        print("Invalid Input")        
            

