def calculate_simple_interest(principal, rate, time):
    interest = (principal * rate * time) / 100
    return interest
principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the rate of interest: "))
time = float(input("Enter the time period (in years): "))
