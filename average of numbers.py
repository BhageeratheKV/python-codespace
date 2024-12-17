def calculate_average(num_list):
    """calculate the average of number in a list"""
    return sum(num_list)/len(num_list)
user_input=input("enter a list of numbers (seperated by spaces):")
num_list=[float(num) for num in user_input.split()]
average=calculate_average(num_list)
print(f"average:{average}")