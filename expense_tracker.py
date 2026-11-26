# Expense Tracker - Python Project

expenses = []

def add_expense():
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    date = input("Enter date (DD-MM-YYYY): ")

    expense = {
        "category": category,
        "amount": amount,
        "date": date
    }
    expenses.append(expense)
    print("Expense added successfully!\n")


def view_expenses():
    if not expenses:
        print("No expense records found.\n")
        return

    print("\nNo.  Category       Amount       Date")
    print("------------------------------------------")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i:<4} {expense['category']:<14} ₹{expense['amount']:<11.2f} {expense['date']}")
    print()


def show_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total expenses: ₹{total:.2f}\n")


def search_expense():
    category = input("Enter category to search: ").lower()
    matches = [expense for expense in expenses if expense["category"].lower() == category]

    if not matches:
        print("No matching expenses found.\n")
        return

    print("\nMatching expenses:")
    for expense in matches:
        print(f"{expense['category']} - ₹{expense['amount']:.2f} - {expense['date']}")
    print()


def delete_expense():
    view_expenses()
    if not expenses:
        return

    try:
        number = int(input("Enter record number to delete: "))
        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            print(f"Deleted {removed['category']} expense.\n")
        else:
            print("Invalid record number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def main():
    while True:
        print("===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Expenses")
        print("4. Search Expense")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            search_expense()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
