from crudOperations import add_Employee,view_Employee,del_Employee,update_Employee

print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
print("1. Add employee")
print("2. View employee")
print("3. Delete employee")
print("4. Update employee")
print("5. Exit")

chooseOption=int(input("Choose any one of the options above to proceed "))

if chooseOption == 1:
    emp_name = input("Enter emp_name : --- ").strip()
    emp_sal = float(input("Enter emp_sal : --- "))
    emp_dept = input("Enter emp_dept : --- ").strip()
    emp_loc = input("Enter emp_loc : --- ").strip()

    add_Employee(emp_name,emp_sal,emp_dept,emp_loc)

elif chooseOption == 2:
   
    view_Employee()

elif chooseOption == 3:
     emp_iddd=int(input("Enter emp_id here : --- "))
     del_Employee(emp_iddd)

elif chooseOption == 4:
    emp_id = int(input("Enter emp_id to update: "))
    new_name = input("Enter new emp_name: ").strip()
    new_sal = float(input("Enter new emp_sal: "))
    new_dept = input("Enter new emp_dept: ").strip()
    new_loc = input("Enter new emp_loc: ").strip()
    update_Employee(emp_id,new_name,new_sal,new_dept,new_loc)

elif chooseOption == 5:
    print("=====Exiting program=====")

else:
    print("Invalid options")
