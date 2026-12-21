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

                                                with open(CSV_FILE, "r", newline="") as file:
                                                        for description, amount in csv.reader(file):
                                                                    print(f"{description} - Rs.{float(amount):.2f}")


                                                                    def total_expenses():
                                                                        total = 0
                                                                            if CSV_FILE.exists():
                                                                                    with open(CSV_FILE, "r", newline="") as file:
                                                                                                for row in csv.reader(file):
                                                                                                                if len(row) == 2:
                                                                                                                                    total += float(row[1])

                                                                                                                                        print("Total Expenses: Rs.", total)


                                                                                                                                        def main():
                                                                                                                                            while True:
                                                                                                                                                    print("\n===== EXPENSE TRACKER =====")
                                                                                                                                                            print("1. Add Expense")
                                                                                                                                                                    print("2. View Expenses")
                                                                                                                                                                            print("3. View Total Spent")
                                                                                                                                                                                    print("4. Exit")

                                                                                                                                                                                            choice = input("Enter choice: ")

                                                                                                                                                                                                    if choice == "1":
                                                                                                                                                                                                                description = input("Enter description: ")
                                                                                                                                                                                                                            amount = float(input("Enter amount: "))
                                                                                                                                                                                                                                        add_expense(description, amount)

                                                                                                                                                                                                                                                elif choice == "2":
                                                                                                                                                                                                                                                            view_expenses()

                                                                                                                                                                                                                                                                    elif choice == "3":
                                                                                                                                                                                                                                                                                total_expenses()

                                                                                                                                                                                                                                                                                        elif choice == "4":
                                                                                                                                                                                                                                                                                                    print("Thank you!")
                                                                                                                                                                                                                                                                                                                break

                                                                                                                                                                                                                                                                                                                        else:
                                                                                                                                                                                                                                                                                                                                    print("Invalid choice!")


                                                                                                                                                                                                                                                                                                                                    if __name__ == "__main__":
                                                                                                                                                                                                                                                                                                                                        main()