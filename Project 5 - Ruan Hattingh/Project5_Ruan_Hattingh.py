##create functions

##function to calculate tax
def calculate_tax(salary):
    if salary < 15000:
        tax = salary * 0.18
    elif salary in range(15000, 40001):
        tax = salary * 0.26;
    elif salary > 40000:
        tax = salary * 0.36;
    return tax;

## function to calculate bonus 
def calculate_bonus(salary,years):
    if years >= 5:
        bonus = salary * 0.10;
    elif years >= 2:
        bonus = salary * 0.05;
    elif years < 2:
        bonus = 0;
    return bonus;

##Create a payslip
def print_payslip(name,salary,years):
    payslip = f"""
    ╔══════════════════════════════════════╗
    ║    DATABRIDGE SOLUTIONS - PAYSLIP    ║
    ╠══════════════════════════════════════╣
    ║ Employee Name : {name:<21}║
    ║ Gross pay     : R {salary:<19.2f}║
    ║ Tax           : R {calculate_tax(salary):<19.2f}║
    ║ Bonus         : R {calculate_bonus(salary, years):<19.2f}║
    ║ Net pay       : R {salary - calculate_tax(salary) + calculate_bonus(salary, years):<19.2f}║
    ╚══════════════════════════════════════╝
    """
    return payslip;



##Main Program
##Create lists with employee details
employee_names = [];
employee_salaries = [];
employee_years = [];

num_employees = int(input("Enter the number of employees: "));

for i in range(num_employees):
    name = input(f"Enter the name of employee {i + 1}: ");
    salary = float(input(f"Enter the salary of employee {i + 1}: "));
    years = int(input(f"Enter the years of service for employee {i + 1}: "));

    employee_names.append(name.title());
    employee_salaries.append(salary);
    employee_years.append(years);
    
##Print payslips for each employee
for i in range(num_employees):
    print(print_payslip(employee_names[i], employee_salaries[i], employee_years[i]));