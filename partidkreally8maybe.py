import time as t
def ask():
    question = input("===== BANKING =====\n"
                     "1. Check Balance\n" \
                     "2. Deposit Funds\n" \
                     "3. Withdraw Funds\n" \
                     "4. Transistion History\n" \
                     "5. Exit\n"
                     "Select an option (1-5):\n")
    return question
def wait(seconds):
    t.sleep(seconds)
def check_balance(balance):
    print(f"Your current balance is: ${balance:.2f}")
def deposit_funds(balance, history):
    amount = float(input("Enter amount to deposit: $"))
    if amount > 0:
        balance += amount
        print(f"${amount:.2f} deposited successfully.")
        history.append(f"Deposited: ${amount:.2f}")
    else:
        print("Invalid deposit amount.")
    return balance
def withdraw_funds(balance, history):
    amount = float(input("Enter amount to withdraw: $"))
    if 0 < amount <= balance:
        balance -= amount
        print(f"${amount:.2f} withdrawn successfully.")
        history.append(f"Withdrew: ${amount:.2f}")
    else:
        print("Invalid withdrawal amount or insufficient funds.")
    return balance
def transaction_history(history):
    if history:
        print("Transaction History:")
        for record in history:
            print(record)
    else:
        print("No transactions yet.")
        
def main():
    balance = 0.0
    history = []
    while True:
        choice = ask()
        if choice == '1':
            check_balance(balance)
            wait(2)
        elif choice == '2':
            balance = deposit_funds(balance, history)
            wait(2)
        elif choice == '3':
            balance = withdraw_funds(balance, history)
            wait(2)
        elif choice == '4':
            transaction_history(history)
            wait(2)
        elif choice == '5':
            print("Exiting the banking system. Goodbye!")
            break
        else:
            print("Invalid option. Please select a number between 1 and 5.")
main()