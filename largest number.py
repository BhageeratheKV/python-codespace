def find_largest_number(num_list):
    """find the largest number in a list"""
    return max(num_list)
user_input=input("enter a list of numbers(separated by spaces):")
num_list=[float(num) for num in user_input.split()]
largest_number=find_largest_number(num_list)
print(f"largest number:{largest_number}")