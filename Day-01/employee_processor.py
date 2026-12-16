print("Enter Employee Id")
employee_Id = input()
print("Enter Employee Name")
employee_Name = input()
print("Enter Employee Department")
employee_Dept = input()
print("Enter Monthly Salary")
monthly_salary = input()

print("========= EMPLOYEE PROFILE =========")

print("Employee ID:", employee_Id)
print("Name:", employee_Name)
print("Department:", employee_Dept)
print("Monthly Salary:", monthly_salary)
if monthly_salary.isdecimal():
    print("Annual Salary:", int(monthly_salary) * 12)
else:
    print("Invalid Number")



print("======================")



# Result

# Enter Employee Id
# EMP101
# Enter Employee Name
# Rahul
# Enter Employee Department
# Engineering
# Enter Montly Salary
# 42000
# ========= EMPLOYEE PROFILE =========
# Employee ID: EMP101
# Name: Rahul
# Department: Engineering
# Montly Salary: 42000
# Annual Salary: 504000.0
# ======================


