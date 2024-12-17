def calculate_sum(num_list):
    """calculate the sum of all elements in a list"""
    return sum(num_list)
user_input=input("enter a list of numbers (seperated by spaces):")
num_list=[float(num) for num in user_input.split()]
total_sum=calculate_sum(num_list)
print(f"sum of elements:{total_sum}")