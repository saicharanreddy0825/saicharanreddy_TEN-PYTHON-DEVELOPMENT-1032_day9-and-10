"""
DAY 2: Conditions
Problems 6-10
"""

# ============================================
# Problem 6: Check positive, negative or zero
# ============================================
def check_number_sign():
    print("\n--- Problem 6: Check Positive, Negative or Zero ---")
    number = float(input("Enter a number: "))

    if number > 0:
        print(f"{number} is a POSITIVE number")
    elif number < 0:
        print(f"{number} is a NEGATIVE number")
    else:
        print(f"{number} is ZERO")


# ============================================
# Problem 7: Largest among two numbers
# ============================================
def largest_two_numbers():
    print("\n--- Problem 7: Largest Among Two Numbers ---")
    first_number = float(input("Enter first number: "))
    second_number = float(input("Enter second number: "))

    if first_number > second_number:
        print(f"Largest number is: {first_number}")
    elif second_number > first_number:
        print(f"Largest number is: {second_number}")
    else:
        print(f"Both numbers are equal: {first_number}")


# ============================================
# Problem 8: Largest among three numbers
# ============================================
def largest_three_numbers():
    print("\n--- Problem 8: Largest Among Three Numbers ---")
    first_number = float(input("Enter first number: "))
    second_number = float(input("Enter second number: "))
    third_number = float(input("Enter third number: "))

    largest_number = max(first_number, second_number, third_number)

    print(
        f"Largest number among {first_number}, "
        f"{second_number}, {third_number} is: {largest_number}"
    )


# ============================================
# Problem 9: Check even or odd
# ============================================
def check_even_odd():
    print("\n--- Problem 9: Check Even or Odd ---")
    number = int(input("Enter a number: "))

    if number % 2 == 0:
        print(f"{number} is an EVEN number")
    else:
        print(f"{number} is an ODD number")


# ============================================
# Problem 10: Check leap year
# ============================================
def check_leap_year():
    print("\n--- Problem 10: Check Leap Year ---")
    year = int(input("Enter a year: "))

    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{year} is a LEAP YEAR")
    else:
        print(f"{year} is NOT a LEAP YEAR")


# ============================================
# Main execution
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("DAY 2: CONDITIONS")
    print("=" * 50)

    check_number_sign()
    largest_two_numbers()
    largest_three_numbers()
    check_even_odd()
    check_leap_year()

    print("\n" + "=" * 50)
    print("All Day 2 problems completed!")
    print("=" * 50)
