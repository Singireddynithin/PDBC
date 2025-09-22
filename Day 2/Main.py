import mysql.connector
db_connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="nithin@123",
    database="SBIBankDatabase"

)
cursorObj=db_connection.cursor()
def Check_Balance(user_id):
    cursorObj.execute("select * from accounts where user_id=%s",(user_id,))
    Mainbal = cursorObj.fetchone()
    return Mainbal
   
def Withdraw(userid):
    amt= int(input("Enter amount to withdraw : --- "))
    account = Check_Balance(userid)
    if account is None:
         print("❌ No account found for this user. Please create an account first.")
    acId, userId, accType, Main_Amt = account

    if amt > Main_Amt:
        print(f"❌ Insufficient balance! You have only {Main_Amt}")
        return
    

    # else:
    cursorObj.execute("update accounts set acc_bal=acc_bal-%s where user_id = %s",(amt,userId))
    db_connection.commit()
        # cursorObj.execute("select * from accounts where user_id=%s",(userid,))
    # Mainbal = cursorObj.fetchone()
    account = Check_Balance(userid)
    accId, userId, accType, Main_Amt = account
    print(f" {amt} ✅ Withdrawal successful!...",f" Remaining balance is {Main_Amt}")


    # cursorObj.execute("update accounts set acc_bal=acc_bal-%s where user_id=%s")


def signup():
    name=input("Enter your name : ---").strip().lower()
    password=input("Enter your password : --- ").strip()
    userRole=input("Enter role here (Customer / Admin): --- ").strip().lower()
    
    cursorObj.execute("insert into users (user_name,user_pswd,user_role) values (%s,%s,%s)",(name,password,userRole))
    
    db_connection.commit()
    print(f"User {name} signed up successfully as {userRole}")
    
    cursorObj.execute("Select * from users where user_name = %s", (name,))
    
    data=cursorObj.fetchone()
    # print(data)
    user_id,un,up,uRole=data
    print(user_id,"id")
    
    acc_type=input("Enter acc type (savings / current ) : --- ").strip().lower()
    cursorObj.execute("insert into accounts (user_id,acc_type,acc_bal) values (%s,%s,%s)",(user_id,acc_type,5000))
    db_connection.commit()
    print(f"Account created successfully for user id {user_id} with {acc_type} account and balance 5000")
def login():
    name = input("Enter name here : --- ")
    pswd = input("Enter pswd here : --- ")
    role = input("Enter role ( Customer / Admin ) : --- ")
    cursorObj.execute("select * from users where user_name = %s",(name,))
    data=cursorObj.fetchone()
    user_id,userN,userP,userR=data
    print(userR,"role")
    if userR == "Customer":
        print("=====Customer Menu=====")
        print("=====1. Withdraw Amount=====")
        print("=====2. Deposit Amount=====")
        print("=====3. Check Balance=====")
    
    if userR == "Admin":
        print("=====Admin Menu=====")
    chooseOption=int(input("Choose any of the option above : --- "))

    if chooseOption == 1:
        Withdraw(user_id)
    if chooseOption == 3:
        print(Check_Balance(user_id))

print("=====SBI BANK PROJECT=====")
print("1. Signup")
print("2. Login")
print("3. Exit")

chooseOption = int(input("Enter your option : --- "))



if chooseOption == 1:
   signup()

elif chooseOption == 2:
    login()