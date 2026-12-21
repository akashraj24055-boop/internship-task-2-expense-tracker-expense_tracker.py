import csv
from pathlib import Path

CSV_FILE = Path(__file__).with_name("expenses.csv")


def add_expense(description, amount):
    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([description, amount])

    print("Expense added successfully!")


def view_expenses():
    if not CSV_FILE.exists():
        print("No expenses found!")
        return

    with open(CSV_FILE, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(row)


def main():
    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            description = input("Enter description: ")
            amount = input("Enter amount: ")
            add_expense(description, amount)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()