"""
DAY 3: Loops
Problems 11-15
"""

# ============================================
# Problem 11: Print numbers from 1 to 100
# ============================================
def print_1_to_100():
    print("\n--- Problem 11: Print Numbers from 1 to 100 ---")
    print("Numbers from 1 to 100:")
    for number in range(1, 101):
        print(number, end=" ")
    print("\n")


# ============================================
# Problem 12: Print even numbers between 1-100
# ============================================
def print_even_numbers():
    print("\n--- Problem 12: Print Even Numbers Between 1 and 100 ---")
    print("Even numbers from 1 to 100:")
    for number in range(2, 101, 2):
        print(number, end=" ")
    print("\n")


# ============================================
# Problem 13: Sum of first N natural numbers
# ============================================
def sum_first_n_natural():
    print("\n--- Problem 13: Sum of First N Natural Numbers ---")
    number_count = int(input("Enter N (number of natural numbers): "))

    total_sum = 0
    for number in range(1, number_count + 1):
        total_sum += number

    print(f"Sum of first {number_count} natural numbers: {total_sum}")


# ============================================
# Problem 14: Print multiplication table
# ============================================
def print_multiplication_table():
    print("\n--- Problem 14: Print Multiplication Table ---")
    table_number = int(input("Enter a number to print its multiplication table: "))
    table_range = int(input("Enter the range (e.g., 10 for 1x to 10x): "))

    print(f"\nMultiplication Table of {table_number}:")
    for multiplier in range(1, table_range + 1):
        product = table_number * multiplier
        print(f"{table_number} × {multiplier} = {product}")


# ============================================
# Problem 15: Calculate factorial
# ============================================
def calculate_factorial():
    print("\n--- Problem 15: Calculate Factorial ---")
    number = int(input("Enter a number to find its factorial: "))

    if number < 0:
        print("Factorial is not defined for negative numbers!")
    else:
        factorial_result = 1
        for i in range(1, number + 1):
            factorial_result *= i

        print(f"Factorial of {number} is: {factorial_result}")


# ============================================
# Main execution
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("DAY 3: LOOPS")
    print("=" * 50)

    print_1_to_100()
    print_even_numbers()
    sum_first_n_natural()
    print_multiplication_table()
    calculate_factorial()

    print("=" * 50)
    print("All Day 3 problems completed!")
    print("=" * 50)
