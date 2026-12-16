def calculate_annual_salary():
    print("Enter Monthly Salary")
    monthly_salary = input()
    print("Monthly Salary:",monthly_salary)
    try:
        monthly_salary = float(monthly_salary)
        if monthly_salary > 0:
            print("Annual Salary:", monthly_salary * 12)
        else:
            print("Invalid Number")
    except ValueError:
        print("Invalid Number")


def get_employee_details():
    print("Enter Employee Id")
    employee_id = input()
    print("Enter Employee Name")
    employee_name = input()
    print("Enter Employee Department")
    employee_dept = input()
    print("Employee ID:", employee_id)
    print("Name:", employee_name)
    print("Department:", employee_dept)

def main():
    print("========= EMPLOYEE PROFILE =========")
    get_employee_details()
    calculate_annual_salary()
    print("======================")

if __name__ == "__main__":
        main()

    
    




