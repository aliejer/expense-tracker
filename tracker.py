
# Expense Tracker - Installment 7: Remembers and Never Crashes
# Author: Aliejer C. Tortillas
# Description: Clean what users type, print money like money


def print_banner():
    """Display the Expense Tracker banner."""
    print("=" * 40)
    print("EXPENSE TRACKER".center(40))
    print("Make Every Peso Count".center(40))
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Display the goodbye message and program footer."""
    print(f"Goodbye, {name}!")
    print()
    print("-" * 40)
    print("Made by: Aliejer C. Tortillas | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message describing the expense size."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        value = input(prompt).strip().replace(",", "")

        try:
            return float(value)
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from the CSV file and return the list."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                details = line.split(",")

                if len(details) != 3:
                    continue

                try:
                    expense = {
                        "item": details[0],
                        "amount": float(details[1]),
                        "category": details[2]
                    }

                    expenses.append(expense)

                except ValueError:
                    continue

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expense records to the CSV file."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['item']},"
                f"{expense['amount']},"
                f"{expense['category']}\n"
            )


def add_expense(expenses):
    """Ask for expense details, add the record, and save it."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print(size_message(amount))

    save_expenses(expenses)


def show_expenses(expenses):
    """Display all recorded expenses."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        count = 1

        for expense in expenses:
            print(
                f"  {count}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']:.2f}"
            )

            count += 1


def show_total(expenses, tax_percent, budget):
    """Calculate and display totals and budget status."""
    subtotal = 0
    count = 0

    for expense in expenses:
        subtotal += expense["amount"]
        count += 1

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget

    print()
    print(f"Expenses:      {count}")
    print(f"Subtotal:      ${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):   ${tax:.2f}")
    print(f"Grand total:   ${total:.2f}")

    if over_budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > (budget * 0.90):
        print(f"  Careful: only ${budget - total:.2f} left.")
    else:
        print(f"  Within budget. ${budget - total:.2f} left.")


def main():
    """Run the Expense Tracker program."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    while True:
        print_menu()

        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print_footer(name)
            break

        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
