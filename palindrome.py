def is_palindrome(num):
    # Convert number to string for easy comparison
    original_num = str(num)
    reversed_num = original_num[::-1]  # Reverse the string
    return original_num == reversed_num  # Check if original and reversed are the same

# Input from user
num = int(input("Enter a number: "))

# Check if the number is a palindrome
if is_palindrome(num):
    print(f"{num} is a palindrome.")
else:
    print(f"{num} is not a palindrome.")