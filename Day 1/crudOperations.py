from dbConnection import db_connection
db_connect=db_connection()
# print(db_connect) -- This will print the database connection which we taken from the mysql workbench
# print(n,s,d,l) -- This is to show the data which we have given the data in main.py file
cur=db_connect.cursor() # It will help us to communicate with database in workbench
# cur.execute(query,data) -- In this 1st we have to give query as we have to add the employee so we should insert this we have to from the workbench and data should be given here as columns abd values
def add_Employee(n,s,d,l):
    # print(".....Emp added successfully .....")
    
    cur.execute("Insert into employees(emp_name,emp_sal,emp_dept,emp_loc) values(%s,%s,%s,%s)",(n,s,d,l))

    db_connect.commit()
    db_connect.close()
    print(f"{n} employee is added successfully")

def view_Employee():
    cur.execute("Select * from employees")
    data=cur.fetchall()
    print(data)
    db_connect.close() # This is not mandatory without this also we cannot get any issues
    print("=====Data fetched successfully=====")

def del_Employee(id):
    cur.execute("Delete from employees where emp_id = %s",(id,))
    db_connect.commit()
    print(f"Employee with id no : --- {id} is deleted successfully")

def update_Employee(emp_id,new_name,new_sal,new_dept,new_loc):
    cur.execute("Update employees set emp_name = %s, emp_sal = %s, emp_dept = %s, emp_loc = %s WHERE emp_id = %s",(new_name, new_sal, new_dept, new_loc, emp_id))
    db_connect.commit()
    print(f"Employee with id no : ---(emp_id) is updated successfully")