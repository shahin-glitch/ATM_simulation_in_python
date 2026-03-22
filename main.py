# Assuming balance
balance = 1000

# Function to check balance
def check_balance():
    print(f"Your Current Bank balance: ₹{balance}")


# Function to deposit money
def deposit():
    global balance
    amount = float(input("Enter amount to depoit:  "))
    
    if amount > 0 :
        balance += amount
        print("Deposit Successfully!")
        print(f"Your Current Bnk balance : ₹{balance}")
    else:
        print("Invalid amount!")  
        
# Function to withdraw money
def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    
    if amount> balance:
        print("Insufficient balance")
    elif amount<=0: 
        print("Invalid amount")  
    else:
        balance -= amount
        print("Withdraw successfull!")
        print(f"Your Current Bnk balance : ₹{balance}")
 


# Main program  
while True: 
    print("\n=====ATM MENU=====")
    print("1. Check balance") 
    print("2. Deposit Money")
    print("3. Withdraw Money") 
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        check_balance()
    elif choice == '2':
        deposit()
    elif choice == '3':
        withdraw()
    elif choice == '4':
        print("Thank you for using ATM")
        
    
    else:
        print("Invalid choice, pls try again")    
                                 