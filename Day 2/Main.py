import mysql.connector
db_connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="nithin@123",
    database="SBIBankDatabase"

)
cursorObj=db_connection.cursor()
def SearchCustomer():
    cursorObj.execute("select users.user_id,users.user_name,accounts.acc_bal,requests.req_type from users left join accounts using(user_id) left join requests using (user_id) ")
    id = int(input("Enter Searching Customer id : --- "))
    data = cursorObj.fetchall()
    for i in data :
        if i[0] == id:
            print(i)

def RequestRaise(user_id, Req_mode):
    if Req_mode == "Loan":
        qtAmt = int(input("Enter quoting loan amount : --- "))
        cursorObj.execute(
            "insert into requests(user_id, Req_type, Req_bal) values (%s,%s,%s)",
            (user_id, Req_mode, qtAmt)
        )
        db_connection.commit()
        print(f"✅ Loan  Sanctioned Successfully for Amount {qtAmt}")
    else:
        cursorObj.execute(
            "insert into requests(user_id, Req_type) values (%s,%s)",
            (user_id, Req_mode)
        )
        db_connection.commit()
        print(f"✅ {Req_mode} request submitted successfully")

    

                                                                
                                                                                                       
 

def Deposit(user_id):
    DepoAmt=int(input("Enter deposit amount : --- "))
    cursorObj.execute("update accounts set acc_bal=acc_bal+%s where user_id=%s",(DepoAmt,user_id)) 
    db_connection.commit()
    account = Check_Balance(user_id)
    acId, userId, accType, Main_Amt = account
    print(f"✅ {DepoAmt} Deposited successfully ...",f"Updated balance is {Main_Amt}")

def Check_Balance(user_id):
    cursorObj.execute("select * from accounts where user_id=%s",(user_id,))
    Mainbal = cursorObj.fetchone()
    return Mainbal
   
def Withdraw(userid):
    amt= int(input("Enter amount to withdraw : --- "))
    account = Check_Balance(userid)
    # if account is None:
    #      print("❌ No account found for this user. Please create an account first.")
    #      return
    acId, userId, accType, Main_Amt = account

    if amt > Main_Amt:
        print(f"❌ Insufficient balance! You have only {Main_Amt}")
        return
    
    cursorObj.execute("update accounts set acc_bal=acc_bal-%s where user_id = %s",(amt,userId))
    db_connection.commit()

    account = Check_Balance(userid)
    accId, userId, accType, Main_Amt = account
    print(f" {amt} ✅ Withdrawal successful!...",f" Remaining balance is {Main_Amt}")

def signup():
    name = input("Enter your name : ---").strip().lower()
    password = input("Enter your password : --- ").strip()
    userRole = input("Enter role here (Customer / Admin): --- ").strip()
    
    cursorObj.execute("insert into users (user_name,user_pswd,user_role) values (%s,%s,%s)",(name, password, userRole))
    
    db_connection.commit()
    print(f"User {name} signed up successfully as {userRole}")
    
    cursorObj.execute("Select * from users where user_name = %s", (name,))
    
    data = cursorObj.fetchone()
    # print(data)
    user_id,uN,uP,uRole = data
    print(user_id,"id")
    
    acc_type = input("Enter acc type (savings / current ) : --- ").strip().lower()
    cursorObj.execute("insert into accounts (user_id,acc_type,acc_bal) values (%s,%s,%s)",(user_id, acc_type, 5000))
    db_connection.commit()
    print(f"✅ Account created successfully for user id {user_id} with {acc_type} account and balance 5000.")
def login():
    name = input("Enter name here : --- ")
    pswd = input("Enter pswd here : --- ")
    role = input("Enter role ( Customer / Admin ) : --- ")
    cursorObj.execute("select * from users where user_name = %s",(name,))
    data = cursorObj.fetchone()
    user_id,userN,userP,userR = data
    print(userR,"role")
    if userR.lower() == "customer" and userP == pswd:
        print("=====Customer Menu=====")
        print("1. Withdraw Amount")
        print("2. Deposit Amount")
        print("3. Check Balance")
        print("4. Request Raise")
        chooseOption = int(input("Choose any of the options above : --- "))

        if chooseOption == 1:
            Withdraw(user_id)
        elif chooseOption == 2:
            Deposit(user_id)
        elif chooseOption == 3:
            print(Check_Balance(user_id))
        elif chooseOption == 4:
            print("1. Loan    2.Atm_card    3.Check_book    4.Net_banking")
            Req_Type = int(input("Enter any option above here : --- "))
            if Req_Type == 1:
                RequestRaise(user_id, "Loan")
            elif Req_Type == 2:
                RequestRaise(user_id, "Atm_card")
            elif Req_Type == 3:
                RequestRaise(user_id, "Check_book")
            elif Req_Type == 4:
                RequestRaise(user_id, "Net_banking")
            else:
                print("Invalid request type")

    elif userR == userR and userP == pswd:
        print("Admin role")
        print("=====Admin Menu=====")
        print("1. Delete Customer")
        print("2. Search Customer")
        chooseOption = int(input("Choose any of the options above : --- "))
        if chooseOption == 1:
            pass  # implement Delete Customer
        elif chooseOption == 2:
            SearchCustomer()


        


    
    

print("=====SBI BANK PROJECT=====")
print("1. Signup")
print("2. Login")
print("3. Exit")

chooseOption = int(input("Enter your option : --- "))

if chooseOption == 1:
   signup()

elif chooseOption == 2:
    login()
else:
    print(" Exiting program...")