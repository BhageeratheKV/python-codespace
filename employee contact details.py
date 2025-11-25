def save_contact():
    with open("contacts.txt", "a") as file:
        name = input("Enter name: ").strip()
        phone = input("Enter phone: ").strip()
        email = input("Enter email: ").strip()
        file.write(f"{name}, {phone}, {email}\n")
    print("Contact saved! You can view the formatted contact list in 'contacts.txt'.")

def format_and_save_contacts():
    try:
        with open("contacts.txt", "r") as file:
            lines = file.readlines()

        if not lines:  # Check if the file is empty
            print("No contacts found! Save a contact first.")
            return

        with open("contacts.txt", "w") as file:
            file.write(f"{'Line':<5} {'Name':<20} {'Phone No':<15} {'Email ID':<25}\n")
            file.write("-" * 70 + "\n")
            for i, line in enumerate(lines, 1):
                try:
                    name, phone, email = line.strip().split(",", 2)  # Avoid errors with extra commas
                    file.write(f"{i:<5} {name:<20} {phone:<15} {email:<25}\n")
                except ValueError:
                    print(f"Skipping invalid line: {line.strip()}")

        print("Contacts formatted and saved to 'contacts.txt'.")

    except FileNotFoundError:
        print("No contacts found! Save a contact first.")

while True:
    choice = input("\nEMPLOYEE CONTACT DETAILS ENTRY USING FILES\n\n"
                   "1. Save Contact\n"
                   "2. Format and Save Contacts\n"
                   "3. Exit\n"
                   "Enter choice: ").strip()

    if choice == "1":
        save_contact()
    elif choice == "2":
        format_and_save_contacts()
    elif choice == "3":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice. Try again!")
