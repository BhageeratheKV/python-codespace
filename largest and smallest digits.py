def find_largest_smallest_digits(num):
    # If the number is negative, convert it to positive
    num = abs(num)
    
    # Initialize largest and smallest digits
    largest_digit = 0
    smallest_digit = 9
    
    # Loop through each digit in the number
    while num > 0:
        digit = num % 10  # Get the last digit
        largest_digit = max(largest_digit, digit)  # Update largest digit
        smallest_digit = min(smallest_digit, digit)  # Update smallest digit
        num = num // 10  # Remove the last digit
    
    return largest_digit, smallest_digit

# Input from user
num = int(input("Enter a number: "))

# Finding the largest and smallest digits
largest, smallest = find_largest_smallest_digits(num)

# Displaying the results
print(f"The largest digit in {num} is {largest}.")
print(f"The smallest digit in {num} is {smallest}.")