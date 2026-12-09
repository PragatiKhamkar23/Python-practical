def calculate_salary(basic_salary, bonus=2000):
    total_salary = basic_salary + bonus
    return total_salary


# Positional Arguments
print("Employee 1 Salary:", calculate_salary(30000, 2000))

# Keyword Arguments
print("Employee 2 Salary:", calculate_salary(bonus=5000, basic_salary=30000))

# Default Arguments
print("Employee 3 Salary:", calculate_salary(25000))