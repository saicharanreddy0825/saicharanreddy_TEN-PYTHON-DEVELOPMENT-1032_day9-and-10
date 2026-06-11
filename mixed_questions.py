"""
Mixed Questions
Problems 26-35
"""

# ============================================
# Problem 26: Reverse a number
# ============================================
def reverse_number():
    print("\n--- Problem 26: Reverse a Number ---")
    user_number = int(input("Enter a number: "))
    
    reversed_number = int(str(abs(user_number))[::-1])
    if user_number < 0:
        reversed_number = -reversed_number
    
    print(f"Original number: {user_number}")
    print(f"Reversed number: {reversed_number}")


# ============================================
# Problem 27: Check palindrome
# ============================================
def check_palindrome():
    print("\n--- Problem 27: Check Palindrome ---")
    user_number = int(input("Enter a number: "))
    
    number_string = str(abs(user_number))
    reversed_string = number_string[::-1]
    
    if number_string == reversed_string:
        print(f"{user_number} is a PALINDROME")
    else:
        print(f"{user_number} is NOT a palindrome")


# ============================================
# Problem 28: Count digits in a number
# ============================================
def count_digits():
    print("\n--- Problem 28: Count Digits in a Number ---")
    user_number = int(input("Enter a number: "))
    
    digit_count = len(str(abs(user_number)))
    print(f"Number: {user_number}")
    print(f"Total digits: {digit_count}")


# ============================================
# Problem 29: Sum of digits
# ============================================
def sum_of_digits():
    print("\n--- Problem 29: Sum of Digits ---")
    user_number = int(input("Enter a number: "))
    
    digits_sum = sum(int(digit) for digit in str(abs(user_number)))
    print(f"Number: {user_number}")
    print(f"Sum of digits: {digits_sum}")


# ============================================
# Problem 30: Generate Fibonacci series up to N
# ============================================
def fibonacci_series():
    print("\n--- Problem 30: Generate Fibonacci Series ---")
    terms_count = int(input("Enter number of Fibonacci terms to generate: "))
    
    if terms_count <= 0:
        print("Please enter a positive number!")
    else:
        first_term = 0
        second_term = 1
        
        print(f"Fibonacci series up to {terms_count} terms:")
        for term_index in range(terms_count):
            print(first_term, end=" ")
            next_term = first_term + second_term
            first_term = second_term
            second_term = next_term
        print("\n")


# ============================================
# Problem 31: Check if number is prime
# ============================================
def check_prime():
    print("\n--- Problem 31: Check if Number is Prime ---")
    user_number = int(input("Enter a number: "))
    
    if user_number < 2:
        print(f"{user_number} is NOT a prime number")
    else:
        is_prime = True
        for divisor in range(2, int(user_number ** 0.5) + 1):
            if user_number % divisor == 0:
                is_prime = False
                break
        
        if is_prime:
            print(f"{user_number} is a PRIME number")
        else:
            print(f"{user_number} is NOT a prime number")


# ============================================
# Problem 32: Print all primes between 1-100
# ============================================
def print_all_primes():
    print("\n--- Problem 32: Print All Prime Numbers Between 1 and 100 ---")
    
    prime_list = []
    for number in range(2, 101):
        is_prime = True
        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                is_prime = False
                break
        if is_prime:
            prime_list.append(number)
    
    print("All prime numbers between 1 and 100:")
    for prime_number in prime_list:
        print(prime_number, end=" ")
    print("\n")


# ============================================
# Problem 33: Count vowels in string
# ============================================
def count_vowels_in_string():
    print("\n--- Problem 33: Count Vowels in String ---")
    user_string = input("Enter a string: ")
    
    vowel_list = "aeiouAEIOU"
    vowel_count = sum(1 for character in user_string if character in vowel_list)
    
    print(f"String: {user_string}")
    print(f"Total vowels: {vowel_count}")


# ============================================
# Problem 34: Reverse a string
# ============================================
def reverse_string():
    print("\n--- Problem 34: Reverse a String ---")
    user_string = input("Enter a string: ")
    
    reversed_string = user_string[::-1]
    print(f"Original string: {user_string}")
    print(f"Reversed string: {reversed_string}")


# ============================================
# Problem 35: Count frequency of each character
# ============================================
def character_frequency():
    print("\n--- Problem 35: Count Frequency of Each Character ---")
    user_string = input("Enter a string: ")
    
    frequency_dict = {}
    for character in user_string:
        if character != " ":  # Ignore spaces
            frequency_dict[character] = frequency_dict.get(character, 0) + 1
    
    print(f"String: {user_string}")
    print("Character frequencies:")
    for character, frequency in frequency_dict.items():
        print(f"  '{character}': {frequency}")


# ============================================
# Main execution
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("MIXED QUESTIONS (Problems 26-35)")
    print("=" * 50)

    reverse_number()
    check_palindrome()
    count_digits()
    sum_of_digits()
    fibonacci_series()
    check_prime()
    print_all_primes()
    count_vowels_in_string()
    reverse_string()
    character_frequency()

    print("=" * 50)
    print("All Mixed problems completed!")
    print("=" * 50)
