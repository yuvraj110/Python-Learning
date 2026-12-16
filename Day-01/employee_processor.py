print("Enter Employee Id")
employee_id = input()
print("Enter Employee Name")
employee_name = input()
print("Enter Employee Department")
employee_dept = input()
print("Enter Monthly Salary")
monthly_salary = input()


def calcualted_salary(salary):
    try:
        monthly_salary = float(salary)
        if monthly_salary > 0:
            print("Annual Salary:", monthly_salary * 12)
        else:
            print("Invalid Number")
    except ValueError:
        print("Invalid Number")


def get_employee_details():
    print("Employee ID:", employee_id)
    print("Name:", employee_name)
    print("Department:", employee_dept)



print("========= EMPLOYEE PROFILE =========")

get_employee_details()
print("Monthly Salary:", monthly_salary)
calcualted_salary(monthly_salary)

print("======================")

    
    




