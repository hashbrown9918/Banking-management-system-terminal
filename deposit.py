import create_account
def deposit():
    try:
        account_no=int(input("enter your account no. ")) 
        if account_no in create_account.data:
            deposit_amt=int(input("Enter Amount -- "))
            if deposit_amt>0:
                create_account.data[account_no]["balance"]=create_account.data[account_no]["balance"]+deposit_amt
                print(f"you have deposited {deposit_amt}rupees")
                print(f"your total balance : {create_account.data[account_no]["balance"]} rupees ")
            else:
                print("invalid deposit")
        else: 
            print("Account not found") 
    except ValueError:
        print("invalid input")



