balance = 5000

def banking_bot():
    global balance

    print("Welcome to Smart AI Banking Bot")
    print("How can I help you today?")

    while True:
        user = input("\nYou: ").lower()

        if "hello" in user or "hi" in user:
            print("Bot: Hello! Welcome to Smart Banking Bot.")

        elif "balance" in user:
            print("Bot: Your current balance is ₹", balance)

        elif "deposit" in user:
            amount = int(input("Enter deposit amount: ₹"))
            balance += amount
            print("Bot: Amount deposited successfully.")
            print("Bot: Updated balance is ₹", balance)

        elif "withdraw" in user:
            amount = int(input("Enter withdrawal amount: ₹"))

            if amount <= balance:
                balance -= amount
                print("Bot: Withdrawal successful.")
                print("Bot: Updated balance is ₹", balance)
            else:
                print("Bot: Insufficient balance.")

        elif "loan" in user:
            print("Bot: We offer personal loans, education loans, and home loans.")

        elif "bye" in user or "exit" in user:
            print("Bot: Thank you for using Smart AI Banking Bot. Goodbye!")
            break

        else:
            print("Bot: Sorry, I can help with balance, deposit, withdraw, and loan queries.")

banking_bot()