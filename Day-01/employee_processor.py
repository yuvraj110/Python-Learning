print("Enter Employee Id")
employee_id = input()
print("Enter Employee Name")
employee_name = input()
print("Enter Employee Department")
employee_dept = input()
print("Enter Monthly Salary")
monthly_salary = input()

print("========= EMPLOYEE PROFILE =========")

print("Employee ID:", employee_id)
print("Name:", employee_name)
print("Department:", employee_dept)
print("Monthly Salary:", monthly_salary)
if monthly_salary.isdecimal() and int(monthly_salary) > 0:
    print("Annual Salary:", int(monthly_salary) * 12)
else:
    print("Invalid Number")



print("======================")



