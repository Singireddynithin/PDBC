import mysql.connector
print(mysql.connector)

def db_connection():
    return mysql.connector.connect(
    host="localhost",
    user="root",
    password="nithin@123",
    database="empmanageSys"
)

print(".....Database connected successfully.....")