# Initial bank account balance
balance = 10000


def check_balance():
    """
    Display the current account balance.
    """
    # Print the available balance
    pass


def deposit():
    """
    Add money to the bank account.
    """
    global balance

    # Get the deposit amount from the user
    # Validate that the amount is greater than zero
    # Add the deposit amount to the current balance
    pass


def withdraw():
    """
    Withdraw money from the bank account.
    """
    global balance

    # Get the withdrawal amount from the user
    # Check whether sufficient balance is available
    # Deduct the withdrawal amount from the balance
    pass


def transfer():
    """
    Transfer money from the account.
    """
    global balance

    # Get the transfer amount from the user
    # Check whether sufficient balance is available
    # Deduct the transfer amount from the balance
    pass


def exit_bank():
    """
    Display a goodbye message before exiting.
    """
    print("Thank you for banking with us!")


# Main banking menu
while True:

    # Display available banking operations
    print("\n===== WELCOME TO SBI BANK =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Exit")

    # Get the user's menu choice
    choice = int(input("Enter your choice: "))

    # Execute the selected banking operation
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
        break  # Terminate the banking application

    else:
        # Handle invalid menu selections
        print("Invalid choice!")
