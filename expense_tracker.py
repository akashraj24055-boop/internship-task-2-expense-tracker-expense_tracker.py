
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

    total = 0

    with open(CSV_FILE, "r") as file:
        reader = csv.reader(file)

        print("\n--- Expense List ---")

        for row in reader:
            if len(row) == 2:
                print(row[0], "-", "Rs.", row[1])
                total += float(row[1])

    print("Total Expenses: Rs.", total)


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            description = input("Enter expense name: ")

            try:
                amount = float(input("Enter amount: "))

                if amount <= 0:
                    print("Enter a positive amount!")
                    continue

                add_expense(description, amount)

            except ValueError:
                print("Please enter a valid amount!")

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()

