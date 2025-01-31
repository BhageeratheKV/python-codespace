class TrainBooking:
    def __init__(self, source, destination, available_seats, berth_types, time_slots):
        self.source = source
        self.destination = destination
        self.available_seats = available_seats
        self.berth_types = berth_types
        self.time_slots=time_slots 

    def book_tickets(self, num_tickets, berth_choice, time_choice):
        try:
            if num_tickets<=0 or num_tickets>self.available_seats:
                raise ValueError("invalid tickets quantity")
            if not(1 <= berth_choice <= len(self.berth_types)) or not (1 <= time_choice <= len(self.time_slots)):
                raise ValueError("invalid berth or time choice")
            self.available_seats-=num_tickets
            print(f"booking details:{self.source} to {self.destination}\n")
            print(f"berth types:{self.berth_types[berth_choice-1]}\n time slot:{self.time_slots[time_choice-1]}\n")
            print(f"total tickets:{num_tickets} \n\n total cost:₹{1000*num_tickets}")
            print(f"successfully booked {num_tickets} tickets(s)")
        except ValueError as e:
            print(f"Error:{e}")
train=TrainBooking("coimbatore","chennai",100,["sleeper","AC chair","AC sleeper"], ["6.00am","2.00pm","6.00pm","10.00pm"])

try:
    print("\n berths:\n 1.sleeper \n 2.AC chair \n 3.AC sleeper")
    berth_choice=int(input("choose berth:"))










    .
    
    print("\n times:\n 1.6.00am \n 2.2.00pm \n3.6.00pm \n4.10.00pm")
    time_choice=int(input("choose time:"))
    num_tickets=int(input("\n enter number of tickets:"))
    train.book_tickets(num_tickets, berth_choice, time_choice)
except ValueError:
    print("invalid input!")

