"""
DAY 5: Lists, Tuples, Dictionary, Set
Problems 21-25
"""

# ============================================
# Problem 21: Create list of 10 numbers
# ============================================
def create_and_print_list():
    print("\n--- Problem 21: Create List of 10 Numbers ---")
    number_list = []

    print("Enter 10 numbers:")
    for index in range(10):
        user_number = float(input(f"Enter number {index + 1}: "))
        number_list.append(user_number)

    print(f"\nYour list: {number_list}")


# ============================================
# Problem 22: Find largest element in list
# ============================================
def find_largest_in_list():
    print("\n--- Problem 22: Find Largest Element in List ---")
    number_list = []

    list_size = int(input("Enter the size of list: "))
    print(f"Enter {list_size} numbers:")

    for index in range(list_size):
        user_number = float(input(f"Enter number {index + 1}: "))
        number_list.append(user_number)

    if len(number_list) > 0:
        largest_element = max(number_list)
        print(f"List: {number_list}")
        print(f"Largest element: {largest_element}")
    else:
        print("List is empty!")


# ============================================
# Problem 23: Calculate sum of list elements
# ============================================
def calculate_sum_of_list():
    print("\n--- Problem 23: Calculate Sum of All Elements ---")
    number_list = []

    list_size = int(input("Enter the size of list: "))
    print(f"Enter {list_size} numbers:")

    for index in range(list_size):
        user_number = float(input(f"Enter number {index + 1}: "))
        number_list.append(user_number)

    total_sum = sum(number_list)

    print(f"List: {number_list}")
    print(f"Sum of all elements: {total_sum}")


# ============================================
# Problem 24: Count even numbers in list
# ============================================
def count_even_numbers():
    print("\n--- Problem 24: Count Even Numbers in List ---")
    number_list = []

    list_size = int(input("Enter the size of list: "))
    print(f"Enter {list_size} numbers:")

    for index in range(list_size):
        user_number = int(input(f"Enter number {index + 1}: "))
        number_list.append(user_number)

    even_count = 0

    for number in number_list:
        if number % 2 == 0:
            even_count += 1

    print(f"List: {number_list}")
    print(f"Total even numbers: {even_count}")


# ============================================
# Problem 25: Remove duplicates using set
# ============================================
def remove_duplicates():
    print("\n--- Problem 25: Remove Duplicate Elements Using Set ---")
    number_list = []

    list_size = int(input("Enter the size of list: "))
    print(f"Enter {list_size} numbers:")

    for index in range(list_size):
        user_number = int(input(f"Enter number {index + 1}: "))
        number_list.append(user_number)

    print(f"\nOriginal list: {number_list}")

    unique_elements_set = set(number_list)
    unique_list = list(unique_elements_set)

    print(f"List with duplicates removed: {unique_list}")
    print(f"Duplicate elements removed: {len(number_list) - len(unique_list)}")


# ============================================
# Main execution
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("DAY 5: LISTS, TUPLES, DICTIONARY, SET")
    print("=" * 50)

    create_and_print_list()
    find_largest_in_list()
    calculate_sum_of_list()
    count_even_numbers()
    remove_duplicates()

    print("\n" + "=" * 50)
    print("All Day 5 problems completed!")
    print("=" * 50)
