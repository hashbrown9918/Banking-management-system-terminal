import create_account
def deposit():
    try:
        account_no=int(input("Enter Your Account No. -- ")) 
        if account_no in create_account.data:
            deposit_amt=int(input("Enter Amount -- "))
            if deposit_amt>0:
                create_account.data[account_no]["balance"]=create_account.data[account_no]["balance"]+deposit_amt
                create_account.data[account_no]["history"].append(deposit_amt)
                print(f"you have deposited -- {deposit_amt} Rupees") 
                print(f"your total balance -- {create_account.data[account_no]["balance"]} Rupees ")
            else:
                print("invalid deposit")
        else: 
            print("Account not found") 
    except ValueError:
        print("invalid input")



