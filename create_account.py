
data={}
acc_no=1001
def create_account():
    global acc_no
    try:
        name=input("enter your name -- ")
        age=int(input("enter your age -- "))
        if age<18:
            print("you does not meet the age requirement to create an account" )
        else:
                contact_id=int(input("enter your contact number -- "))
                if len(str(contact_id))!=10:
                    print("invalid contact number")
                else:

                    first_deposit=int(input("Deposit amount -- "))
                    if first_deposit<0:
                         print("Invalid Amount")
                    else:    
                        data[acc_no]={"name":name,"age":age,"contact_id":contact_id,"balance":first_deposit,"history":[first_deposit]}
                        print("Your account has been created successfully")
                        print(f"{acc_no}:{data[acc_no]}")
                        acc_no=acc_no+1
    except ValueError:
        print("invalid input")
