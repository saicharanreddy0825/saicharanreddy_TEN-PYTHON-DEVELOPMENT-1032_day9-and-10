"""
DAY 4: Functions
Problems 16-20
"""

import math

# ============================================
# Problem 16: Function to find square
# ============================================
def find_square(number):
    """Find the square of a number"""
    return number * number


def problem_16():
    print("\n--- Problem 16: Function to Find Square ---")
    input_number = float(input("Enter a number: "))
    result = find_square(input_number)
    print(f"Square of {input_number} is: {result}")


# ============================================
# Problem 17: Function to find max of two
# ============================================
def find_maximum(first_value, second_value):
    """Find maximum of two numbers"""
    if first_value > second_value:
        return first_value
    else:
        return second_value


def problem_17():
    print("\n--- Problem 17: Function to Find Maximum of Two Numbers ---")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    maximum_value = find_maximum(num1, num2)
    print(f"Maximum between {num1} and {num2} is: {maximum_value}")


# ============================================
# Problem 18: Function to calculate simple interest
# ============================================
def calculate_simple_interest(principal, rate_percent, time_years):
    """Calculate simple interest"""
    return (principal * rate_percent * time_years) / 100


def problem_18():
    print("\n--- Problem 18: Function to Calculate Simple Interest ---")
    principal_amount = float(input("Enter principal amount: "))
    interest_rate = float(input("Enter rate of interest (%): "))
    time_period = float(input("Enter time period (years): "))

    interest = calculate_simple_interest(
        principal_amount, interest_rate, time_period
    )
    total_amount = principal_amount + interest

    print(f"Principal: {principal_amount}")
    print(f"Rate: {interest_rate}%")
    print(f"Time: {time_period} years")
    print(f"Simple Interest: {interest}")
    print(f"Total Amount: {total_amount}")


# ============================================
# Problem 19: Function to check even or odd
# ============================================
def check_number_type(number):
    """Check if number is even or odd"""
    if number % 2 == 0:
        return "EVEN"
    else:
        return "ODD"


def problem_19():
    print("\n--- Problem 19: Function to Check Even or Odd ---")
    input_number = int(input("Enter a number: "))
    number_type = check_number_type(input_number)
    print(f"{input_number} is an {number_type} number")


# ============================================
# Problem 20: Function to calculate circle area
# ============================================
def calculate_circle_area(radius):
    """Calculate area of a circle"""
    return math.pi * radius * radius


def problem_20():
    print("\n--- Problem 20: Function to Calculate Area of Circle ---")
    circle_radius = float(input("Enter radius of circle: "))

    if circle_radius < 0:
        print("Radius cannot be negative!")
    else:
        area = calculate_circle_area(circle_radius)
        print(f"Area of circle with radius {circle_radius} is: {area:.2f}")


# ============================================
# Main execution
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("DAY 4: FUNCTIONS")
    print("=" * 50)

    problem_16()
    problem_17()
    problem_18()
    problem_19()
    problem_20()

    print("\n" + "=" * 50)
    print("All Day 4 problems completed!")
    print("=" * 50)
