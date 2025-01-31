def count_digits(num):
    # If the number is negative, convert it to positive
    num = abs(num)
    
    # If the number is 0, it has 1 digit
    if num == 0:
        return 1

    digit_count = 0
    while num > 0:
        num = num // 10  # Remove the last digit
        digit_count += 1  # Increment digit count
    return digit_count

# Input from user
num = int(input("Enter a number: "))

# Counting the digits in the number
print(f"The number {num} has {count_digits(num)} digits.")