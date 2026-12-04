# SBI BANKING MANAGEMENT SYSTEM

balance = 10000


def check_balance():
    """Display the current account balance."""
    print(f"\nYour current balance is: ₹{balance:.2f}")


def deposit():
    """Deposit money into the account."""
    global balance

    try:
        amount = float(input("Enter deposit amount: ₹"))

        if amount <= 0:
            print("Please enter a valid amount!")
        else:
            balance += amount
            print(f"₹{amount:.2f} deposited successfully!")
            print(f"Updated balance: ₹{balance:.2f}")

    except ValueError:
        print("Invalid input! Please enter a numeric amount.")


def withdraw():
    """Withdraw money from the account."""
    global balance

    try:
        amount = float(input("Enter withdrawal amount: ₹"))

        if amount <= 0:
            print("Please enter a valid amount!")

        elif amount > balance:
            print("Insufficient balance!")

        else:
            balance -= amount
            print(f"₹{amount:.2f} withdrawn successfully!")
            print(f"Remaining balance: ₹{balance:.2f}")

    except ValueError:
        print("Invalid input! Please enter a numeric amount.")


def transfer():
    """Transfer money from the account."""
    global balance

    try:
        receiver = input("Enter receiver's name: ").strip()

        if not receiver:
            print("Receiver name cannot be empty!")
            return

        amount = float(input("Enter transfer amount: ₹"))

        if amount <= 0:
            print("Please enter a valid amount!")

        elif amount > balance:
            print("Insufficient balance for transfer!")

        else:
            balance -= amount
            print(f"₹{amount:.2f} transferred successfully to {receiver}!")
            print(f"Remaining balance: ₹{balance:.2f}")

    except ValueError:
        print("Invalid input! Please enter a numeric amount.")


def exit_bank():
    """Exit the banking application."""
    print("\nThank you for banking with SBI!")
    print("Have a great day!")


# MAIN MENU

while True:

    print("\n===== WELCOME TO SBI BANK =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            check_balance()

        elif choice == 2:
            deposit()

        elif choice == 3:
            withdraw()

        elif choice == 4:
            transfer()

        elif choice == 5:
            exit_bank()
            break

        else:
            print("Invalid choice! Please select 1-5.")

    except ValueError:
        print("Invalid input! Please enter a number.")
