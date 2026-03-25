# Simple Employee Management System (Buggy Version)

# BUG 1: Global variable (bad practice)
employees = []

# Function to add employee
def add_employee(name, salary):

    # BUG 2: No input validation
    employee = {
        "name": name,
        "salary": salary
    }

    employees.append(employee)


# Function to get employee by index
def get_employee(index):

    # BUG 3: No boundary check
    return employees[index]


# Function to calculate average salary
def calculate_average_salary():

    total = 0

    # BUG 4: Loop error + division by zero
    for i in range(len(employees) + 1):
        total += employees[i]["salary"]

    return total / len(employees)


# Function to delete employee
def delete_employee(index):

    # BUG 5: Wrong deletion logic
    employees.pop()


# Test calls
add_employee("Ali", 50000)
add_employee("Sara", 60000)

print(get_employee(5))  # invalid index
print(calculate_average_salary())
delete_employee(0)
