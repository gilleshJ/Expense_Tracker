import csv
import os

expenses = []
monthly_budget = 0

def add_expense():
    print("\n--- Add New Expense ---")
    date = input("Enter the date (YYYY-MM-DD): ")
    category = input("Enter the category (e.g., Food, Travel, Bills): ")
    try:
        amount = float(input("Enter the amount spent: $"))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return
    description = input("Enter a brief description: ")
    expense = {
        'date': date,
        'category': category,
        'amount': amount,
        'description': description
    }
    expenses.append(expense)
    print(f"\nExpense of ${amount:.2f} for {category} added successfully!")

def view_expenses():
    print("\n--- All Expenses ---")
    if len(expenses) == 0:
        print("No expenses recorded yet!")
        return
    for i, expense in enumerate(expenses, 1):
        if not all(key in expense for key in ['date', 'category', 'amount', 'description']):
            print(f"Entry {i} is incomplete - skipping!")
            continue
        print(f"\nExpense #{i}")
        print(f"  Date:        {expense['date']}")
        print(f"  Category:    {expense['category']}")
        print(f"  Amount:      ${expense['amount']:.2f}")
        print(f"  Description: {expense['description']}")
        print(f"  {'-'*30}")

def set_budget():
    global monthly_budget
    print("\n--- Set Monthly Budget ---")
    try:
        monthly_budget = float(input("Enter your monthly budget: $"))
        print(f"\nMonthly budget set to ${monthly_budget:.2f}")
    except ValueError:
        print("Invalid amount! Please enter a number.")

def track_budget():
    print("\n--- Budget Tracker ---")
    if monthly_budget == 0:
        print("No budget set yet! Please set a budget first.")
        return
    total = sum(expense['amount'] for expense in expenses)
    print(f"  Monthly Budget:   ${monthly_budget:.2f}")
    print(f"  Total Spent:      ${total:.2f}")
    if total > monthly_budget:
        print(f"\nWarning! You have exceeded your budget by ${total - monthly_budget:.2f}!")
    else:
        remaining = monthly_budget - total
        print(f"\nYou have ${remaining:.2f} left for the month!")

def save_expenses():
    print("\n--- Saving Expenses ---")
    with open('expenses.csv', 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['date', 'category', 'amount', 'description'])
        writer.writeheader()
        writer.writerows(expenses)
    print(f"{len(expenses)} expense(s) saved to expenses.csv!")

def load_expenses():
    global expenses
    print("\n--- Loading Expenses ---")
    if not os.path.exists('expenses.csv'):
        print("No saved expenses found. Starting fresh!")
        return
    with open('expenses.csv', 'r') as file:
        reader = csv.DictReader(file)
        expenses = [{
            'date': row['date'],
            'category': row['category'],
            'amount': float(row['amount']),
            'description': row['description']
        } for row in reader]
    print(f"{len(expenses)} expense(s) loaded successfully!")

def main_menu():
    load_expenses()
    while True:
        print("\n================================")
        print("   Personal Expense Tracker")
        print("================================")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Set Budget")
        print("4. Track Budget")
        print("5. Save Expenses")
        print("6. Exit")
        print("================================")
        choice = input("Enter your choice (1-6): ")
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            set_budget()
        elif choice == '4':
            track_budget()
        elif choice == '5':
            save_expenses()
        elif choice == '6':
            save_expenses()
            print("\nThank you for using Personal Expense Tracker!")
            print("Goodbye!")
            break
        else:
            print("\nInvalid choice! Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main_menu()