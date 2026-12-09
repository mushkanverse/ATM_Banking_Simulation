
# ATM Banking Simulation System

balance = 10000
pin = "1234"

def check_balance():
    print("\nYour available balance is: Rs.", balance)

def deposit():
    global balance
    amount = float(input("Enter amount to deposit: Rs. "))

    if amount > 0:
        balance += amount
        print("Amount deposited successfully!")
        print("Updated balance: Rs.", balance)
    else:
        print("Invalid deposit amount!")

def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: Rs. "))

    if amount <= 0:
        print("Invalid withdrawal amount!")
    elif amount > balance:
        print("Insufficient balance!")
    else:
        balance -= amount
        print("Please collect your cash.")
        print("Remaining balance: Rs.", balance)

def change_pin():
    global pin
    old_pin = input("Enter your current PIN: ")

    if old_pin == pin:
        new_pin = input("Enter your new 4-digit PIN: ")

        if len(new_pin) == 4 and new_pin.isdigit():
            pin = new_pin
            print("PIN changed successfully!")
        else:
            print("PIN must contain exactly 4 digits.")
    else:
        print("Incorrect current PIN!")

# Main Program

print("================================")
print("   WELCOME TO ATM BANKING")
print("================================")

entered_pin = input("Enter your ATM PIN: ")

if entered_pin == pin:

    while True:
        print("\n------ ATM MENU ------")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                check_balance()

            elif choice == "2":
                deposit()

            elif choice == "3":
                withdraw()

            elif choice == "4":
                change_pin()

            elif choice == "5":
                print("Thank you for using our ATM!")
                break

            else:
                print("Invalid choice! Try again.")

        except ValueError:
            print("Please enter a valid numeric amount.")

else:
    print("Incorrect PIN! Access Denied.")
