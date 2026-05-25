import getpass
print("\n"+"=="*50)
print ("WELCOME TO PYTHON BANKING SYSTEM")
print("=="*50+"\n")

# Initial Data
balance=5000.00
pin="1234"

# User Authentication

entered_pin=getpass.getpass("Enter your 4 digit PIN: ")
if entered_pin==pin:
    print("\n Login Successfull! \n")
    while True:
        print("Choose Transaction:")
        print("1. Check balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        choice=input("Enter your Choice (1-4):")
    # Check balance
        if choice=='1':
            print(f"\n Your current balance is : ${balance:.2f}\n")
    
        # deposit Money
        elif choice=='2':
            try:
                amount=float(input("Enter Amount to be deposit : $"))
                if(amount>0):
                    balance+=amount
                    print(f"${amount:.2f} deposited successfully.")
                    print(f"updated balance is : ${balance:.2f}\n")
                else:
                    print("Amount entered should be greater than zero")
            except ValueError:
                print("Invalid Amount! Please enter a correct amount")
        
        # withdraw amount
        elif choice=='3':
                try:
                    amount=float(input("Enter Amount to Withdraw : $"))
                    if amount<=0:
                        print("Amount must be greater than zero\n")
                    elif amount>balance:
                        print("Insufficient Balance!\n")
                    elif amount>20000:
                        print("Transaction Limit exceeded! Maximum withdraw is $20000.\n")
                    else:
                        balance-=amount
                        print(f"${amount:.2f} withdrawn successfully.")
                        print(f"Updated balance is: ${balance:.2f}\n")
                except ValueError:
                    print("Invalid Amount! Please enter a valid number:\n")
        
        # Exit
        elif choice=='4':
            print("Thank you for using our banking system. Have a nice day!\n")
            break
        else:
            print("Invalid Choice! Please select a valid option (1-4).\n")
else:
    print("\nInvalid PIN! Access Denied.\n")



