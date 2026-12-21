import random

#Task 1
employees = ["John Doe", "Jane Smith", "Alice Johnson", "Bob Brown", "Charlie Davis"]

#Task 2

for employee in employees:
    print("EMPLOYEE NAME:", employee)

#Task 3

print("EMPLOYEE NAME:", employees[2])


#Task 4
employees.append("David Wilson")

#Task 5
employees[1] = "Emily Clark"

#Task 6
employees.remove("Bob Brown")

#Task 7
print(employees)

#Task 8

print("Total number of employees:", len(employees))

employees.sort()
print(employees)

employees.reverse()
print(employees)

random.shuffle(employees)
print(employees)

