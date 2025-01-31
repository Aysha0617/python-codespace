# Employee Payroll System

# Get employee details
name = input("Enter the employee's name: ")
id_number = input("Enter the employee's ID: ")
position = input("Enter the employee's position: ")

# Handle potential errors in salary input
try:
    monthly_salary = float(input("Enter the employee's monthly salary: "))
except ValueError:
    print("Invalid input! Monthly salary must be a number.")
    exit()

# Create a tuple for employee information
employee = (name, id_number, position, monthly_salary)

# Payroll calculations
gross_pay = employee[3] * 12 # Annual salary
pf = gross_pay * 0.1 # 10% Provident Fund
net_pay = gross_pay - pf # Net pay after PF deduction

# Display Payroll Information
print("\n" + "*" * 20)
print("** EMPLOYEE PAYROLL **")
print("*" * 20)
print(f"Name: {employee[0]}")
print(f"ID: {employee[1]}")
print(f"Position: {employee[2]}")
print(f"Monthly Salary: ${employee[3]:,.2f}")
print(f"Gross Pay (Annual): ${gross_pay:,.2f}")
print(f"Provident Fund (10%): ${pf:,.2f}")
print(f"Net Pay (Annual): ${net_pay:,.2f}")
print("*" * 20)
