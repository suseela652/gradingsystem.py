balance = 1000  # initial balance

def show_menu():
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

while True:
    show_menu()
    
    try:
        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            print(f"Your current balance is: {balance}")

        elif choice == 2:
            deposit = float(input("Enter amount to deposit: "))
            if deposit > 0:
                balance += deposit
                print(f"Successfully deposited {deposit}")
            else:
                print("Invalid deposit amount!")

        elif choice == 3:
            withdraw = float(input("Enter amount to withdraw: "))
            if withdraw > 0 and withdraw <= balance:
                balance -= withdraw
                print(f"Successfully withdrawn {withdraw}")
            elif withdraw > balance:
                print("Insufficient balance!")
            else:
                print("Invalid withdrawal amount!")

        elif choice == 4:
            print("Thank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1-4.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")