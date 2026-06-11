"""
DAY 1: Variables, Data Types, I/O, Operators
Problems 1-5
"""

# ============================================
# Problem 1: Sum of two numbers
# ============================================
def sum_two_numbers():
    print("\n--- Problem 1: Sum of Two Numbers ---")
    first_number = float(input("Enter first number: "))
    second_number = float(input("Enter second number: "))
    total_sum = first_number + second_number
    print(f"Sum of {first_number} and {second_number} is: {total_sum}")


# ============================================
# Problem 2: Calculate area of rectangle
# ============================================
def rectangle_area():
    print("\n--- Problem 2: Area of Rectangle ---")
    length = float(input("Enter length of rectangle: "))
    width = float(input("Enter width of rectangle: "))
    area = length * width
    print(f"Area of rectangle with length {length} and width {width} is: {area}")


# ============================================
# Problem 3: Calculate simple interest
# ============================================
def simple_interest():
    print("\n--- Problem 3: Simple Interest ---")
    principal_amount = float(input("Enter principal amount: "))
    annual_rate_percent = float(input("Enter annual rate of interest (%): "))
    time_period_years = float(input("Enter time period (years): "))

    simple_interest_amount = (
        principal_amount * annual_rate_percent * time_period_years
    ) / 100
    total_amount = principal_amount + simple_interest_amount

    print(f"Principal: {principal_amount}")
    print(f"Rate: {annual_rate_percent}%")
    print(f"Time: {time_period_years} years")
    print(f"Simple Interest: {simple_interest_amount}")
    print(f"Total Amount: {total_amount}")


# ============================================
# Problem 4: Convert Celsius to Fahrenheit
# ============================================
def celsius_to_fahrenheit():
    print("\n--- Problem 4: Celsius to Fahrenheit ---")
    temperature_celsius = float(input("Enter temperature in Celsius: "))
    temperature_fahrenheit = (temperature_celsius * 9 / 5) + 32
    print(f"{temperature_celsius}°C = {temperature_fahrenheit}°F")


# ============================================
# Problem 5: Calculate HRA and DA
# ============================================
def calculate_hra_da():
    print("\n--- Problem 5: Calculate HRA and DA ---")
    basic_salary = float(input("Enter employee basic salary: "))

    hra_percent = 20
    da_percent = 10

    hra_amount = (basic_salary * hra_percent) / 100
    da_amount = (basic_salary * da_percent) / 100
    gross_salary = basic_salary + hra_amount + da_amount

    print(f"Basic Salary: {basic_salary}")
    print(f"HRA (20%): {hra_amount}")
    print(f"DA (10%): {da_amount}")
    print(f"Gross Salary: {gross_salary}")


# ============================================
# Main execution
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("DAY 1: VARIABLES, DATA TYPES, I/O, OPERATORS")
    print("=" * 50)

    sum_two_numbers()
    rectangle_area()
    simple_interest()
    celsius_to_fahrenheit()
    calculate_hra_da()

    print("\n" + "=" * 50)
    print("All Day 1 problems completed!")
    print("=" * 50)
