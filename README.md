# Finance Tracker (CLI) 💰

A **command-line Finance Tracker application** built using **Python** that helps users manage their **income and expenses**, track balances, and maintain a simple passbook-style transaction history.

This project demonstrates core Python concepts such as file handling, modular design, data persistence, and user input validation.

---

## Features

### ✅ Core Functionality
- Add **Income**
- Add **Expenses** with categories
- View **Current Balance**
- Display **All Transactions** in a formatted passbook
- Persist data using **JSON storage**
- Remove all transactions (with confirmation)

### 📂 Data Persistence
- Transactions are saved locally in a JSON file
- Data is automatically loaded when the app starts

---

## Expense Categories

Expenses must belong to one of the following categories:
- `food`
- `travel`
- `shopping`
- `other`

Invalid categories are rejected and re-prompted.

---

## Project Structure

```txt
.
├── main.py                 # Entry point (menu-driven CLI)
├── finance_manager.py      # Core finance logic and data handling
├── data/
│   └── transactions.json  # Stored transaction data (auto-created)
├── main.spec               # PyInstaller spec file (CLI build)
└── README.md               # Project documentation
