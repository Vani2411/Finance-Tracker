import json
import datetime
import os

# Directory and file where data will be stored
DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "transactions.json")

# This will hold all income & expense records in memory
transactions = []


def get_timestamp():
    """Return current date and time as strings."""
    now = datetime.datetime.now()
    date_str = now.date().isoformat()          # e.g. '2025-11-20'
    time_str = now.time().strftime("%H:%M:%S") # e.g. '14:35:10'
    return date_str, time_str


def category_call(category: str) -> int:
    """Validate category. Return 0 if valid, 1 if invalid."""
    allowed = ["food", "travel", "shopping", "other"]
    if category not in allowed:
        print("❌ Invalid category. Please choose from food, travel, shopping, or other.\n")
        return 1
    return 0


def load_transactions():
    """Load transactions from JSON file into memory."""
    global transactions

    # Make sure data folder exists
    os.makedirs(DATA_DIR, exist_ok=True)        

    try:
        with open(DATA_FILE, "r") as f:
            transactions = json.load(f)
    except FileNotFoundError:
        # No file yet – start with an empty list
        transactions = []
    except json.JSONDecodeError:
        print("⚠️ Could not read transactions file (invalid JSON). Starting with empty list.")
        transactions = []


def save_transactions():
    """Save current transactions list to JSON file."""
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(transactions, f, indent=4)


def add_income():
    amount_str = input("Enter income amount: ")
    try:
        amount = float(amount_str)
        if amount <= 0:
            print("❌ Amount must be positive.\n")
            return

        date_str, time_str = get_timestamp()

        transactions.append({
            "type": "income",
            "amount": amount,
            "date": date_str,
            "time": time_str
        })

        save_transactions()
        print("✅ Income added successfully!\n")
    except ValueError:
        print("❌ Invalid amount. Please enter a number.\n")


def add_expense():
    amount_str = input("Enter expense amount: ")
    try:
        amount = float(amount_str)
        if amount <= 0:
            print("❌ Amount must be positive.\n")
            return

        category = input("Enter category (food/travel/shopping/other): ").strip().lower()

        # Ask again until valid category
        while category_call(category) == 1:
            category = input("Enter category (food/travel/shopping/other): ").strip().lower()

        date_str, time_str = get_timestamp()

        transactions.append({
            "type": "expense",
            "amount": amount,
            "category": category,
            "date": date_str,
            "time": time_str
        })

        save_transactions()
        print("✅ Expense added successfully!\n")
    except ValueError:
        print("❌ Invalid amount. Please enter a number.\n")


def calculate_balance() -> float:
    income_total = 0
    expense_total = 0

    for t in transactions:
        if t["type"] == "income":
            income_total += t["amount"]
        elif t["type"] == "expense":
            expense_total += t["amount"]

    return income_total - expense_total


def show_balance():
    balance = calculate_balance()
    print(f"💰 Your current balance is: £{balance:.2f}\n")


def show_transactions():
    if not transactions:
        print("No transactions yet!\n")
        return

    print("\n===================== PASSBOOK =====================")
    print(f"{'No.':<4} {'Date':<10} {'Time':<8} {'Type':<10} {'Category':<12} {'Debit':>10} {'Credit':>10}")
    print("-" * 70)

    for idx, t in enumerate(transactions, start=1):
        date = t.get("date", "")
        time = t.get("time", "")
        t_type = t.get("type", "")
        category = t.get("category", "-") if t_type == "expense" else "-"

        # Allocate debit/credit columns
        if t_type == "income":
            debit_str = "-"
            credit_str = f"{t['amount']:.2f}"
        else:
            debit_str = f"{t['amount']:.2f}"
            credit_str = "-"

        print(
            f"{idx:<4} {date:<10} {time:<8} {t_type:<10} {category:<12} "
            f"{debit_str:>10} {credit_str:>10}"
        )

    print("=" * 70 + "\n")

def remove_transactions():
    confirmation = input("Do you really want to remove all transactions? (yes/no): ").strip().lower()

    if confirmation == "yes":
        transactions.clear()
        save_transactions()
        print("✅ All transactions have been removed.\n")
    else:
        print("❌ Operation cancelled. No transactions were removed.\n")

# Load data when this module is imported
load_transactions()
