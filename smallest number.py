def find_smallest_number(num_list):
    """find the smallest number in a list"""
    return min(num_list)
user_input=input("enter a list of numbers(separated by spaces):")
num_list=[float(num) for num in user_input.split()]
smallest_number=find_smallest_number(num_list)
print(f"smallest number:{smallest_number}")