import csv

FILE_NAME = "expenses.csv"

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, amount])

    print("Expense added successfully!")


def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            total = 0
            print("\nYour Expenses:")

            for row in reader:
                print(row[0], "-", row[1])
                total += float(row[1])

            print("Total Expense:", total)

    except FileNotFoundError:
        print("No expenses found.")


while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")