import csv
import math
from pathlib import Path

CSV_FILE = Path(__file__).with_name("expenses.csv")


def add_expense(description, amount):
    description = description.strip()

    if not description:
        print("Expense name cannot be empty!")
        return

    if not math.isfinite(amount) or amount <= 0:
        print("Enter a valid positive amount!")
        return

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([description, f"{amount:.2f}"])

    print("Expense added successfully!")


def view_expenses():
    if not CSV_FILE.exists() or CSV_FILE.stat().st_size == 0:
        print("No expenses found!")
        return

    total = 0.0
    count = 0

    print("\n--- Expense List ---")

    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) != 2:
                    print("Invalid record skipped!")
                    continue

                try:
                    amount = float(row[1])
                except ValueError:
                    print("Invalid amount skipped!")
                    continue

                if not row[0].strip() or not math.isfinite(amount) or amount <= 0:
                    print("Invalid record skipped!")
                    continue

                print(f"{row[0]} - Rs. {amount:.2f}")
                total += amount
                count += 1

    except OSError as error:
        print("File error:", error)
        return

    if count == 0:
        print("No valid expenses found!")
        return

    print("--------------------")
    print(f"Total Expenses: Rs. {total:.2f}")
    print(f"Number of Expenses: {count}")


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            description = input("Enter expense name: ")

            try:
                amount = float(input("Enter amount: "))
                add_expense(description, amount)
            except ValueError:
                print("Please enter a valid amount!")

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
