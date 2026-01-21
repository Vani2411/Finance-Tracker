# import datetime

# transactions = []  # this will store all income & expenses as dicts

# date = datetime.datetime.now().date()
# time = datetime.datetime.now().time()

# def add_income():
#     amount_str = input("Enter income amount: ")
#     try:
#         amount = float(amount_str)
#         if amount <= 0:
#             print("❌ Amount must be positive.\n")
#             return
#         transactions.append({
#             "type": "income",
#             "amount": amount,
#             "date": date,
#             "time": time
#         })
#         print("✅ Income added successfully!\n")
#     except ValueError:
#         print("❌ Invalid amount. Please enter a number.\n")

# def add_expense():
#     amount_str = input("Enter expense amount: ")
#     try:
#         amount = float(amount_str)
#         i=1
#         if amount <= 0:
#             print("❌ Amount must be positive.\n")
#             return
#         category = input("Enter category (food/travel/shopping/other): ").strip().lower()
#         while i == 1:
#             i = category_call(category)
#             if i == 1:
#                 category = input("Enter category (food/travel/shopping/other): ").strip().lower()
#             else:
#                 break
            
#         transactions.append({
#             "type": "expense",
#             "amount": amount,
#             "category": category,
#             "date": date,
#             "time": time
#         })
#         print("✅ Expense added successfully!\n")
#     except ValueError:
#         print("❌ Invalid amount. Please enter a number.\n")

# def category_call(category):
    
#     if category not in ["food", "travel", "shopping", "other"]:
#         print("❌ Invalid category. Please choose from food, travel, shopping, or other.\n")
#         return 1
#     else:
#         return 0

# def calculate_balance():
#     income_total = 0
#     expense_total = 0

#     for t in transactions:
#         if t["type"] == "income":
#             income_total += t["amount"]
#         elif t["type"] == "expense":
#             expense_total += t["amount"]

#     return income_total - expense_total

# def show_balance():
#     balance = calculate_balance()
#     print(f"💰 Your current balance is: £{balance:.2f}\n")

# def show_transactions():
#     if not transactions:
#         print("No transactions yet!\n")
#         return
    
#     print("\n===== All Transactions =====")
#     for t in transactions:
#         print(t)
#     print()


# def menu():
#     while True:
#         print("===== Finance Tracker =====")
#         print("1. Add Income")
#         print("2. Add Expense")
#         print("3. View Balance")
#         print("4. Show All Transactions ")
#         print("5. Exit")

#         choice = input("Choose an option (1-5): ")

#         if choice == "1":
#             add_income()
#             #print("You chose: Add Income")
#         elif choice == "2":
#             add_expense()
#             #print("You chose: Add Expense")
#         elif choice == "3":
#             show_balance()
#             #print("You chose: View Balance")
#         elif choice == "4":
#             show_transactions()
#             #print("You chose: Show All Transactions")
#         elif choice == "5":
#             print("Goodbye!")
#             break
#         else:
#             print("❌ Invalid choice. Try again.\n")

# menu()


from finance_manager import add_income, add_expense, show_balance, show_transactions, remove_transactions

def menu():
    while True:
        print("===== Finance Tracker =====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Balance")
        print("4. Show All Transactions")
        print("5. Remove All Transactions")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            show_balance()
        elif choice == "4":
            show_transactions()
        elif choice == "5":
            remove_transactions()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.\n")


if __name__ == "__main__":
    menu()
