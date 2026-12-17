# Expense Tracker - Installment 6: Every Job a Function
# Author: Aliejer C. Tortillas
# Description: Every Job a Function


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
    print("Made by: Aliejer C. Tortillas | Installment 6")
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


def is_valid_number(value):
    """Check whether the input contains a valid positive number."""
    has_digit = False
    has_decimal = False

    for character in value:
        if character >= "0" and character <= "9":
            has_digit = True
        elif character == "." and not has_decimal:
            has_decimal = True
        else:
            return False

    return has_digit


def get_number(prompt):
    """Ask for a number and repeat until a valid number is entered."""
    while True:
        value = input(prompt)

        if is_valid_number(value):
            return float(value)
        else:
            print("  Please enter a number, e.g. 4.50")


def add_expense(expenses):
    """Ask for expense details and add a record to the list."""
    item = input("Item? ")
    amount = get_number("Amount? ")
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print(size_message(amount))


def show_expenses(expenses):
    """Display all recorded expenses."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        count = 1

        for expense in expenses:
            print(
                f"  {count}. {expense['item']} "
                f"({expense['category']}):\t${expense['amount']}"
            )
            count += 1


def show_total(expenses, tax_percent, budget):
    """Calculate and display expense totals and budget status."""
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
    print(f"Subtotal:      ${subtotal}")
    print(f"Tax ({tax_percent}%):   ${tax}")
    print(f"Grand total:   ${total}")

    if over_budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > (budget * 0.90):
        print(f"  Careful: only ${budget - total} left.")
    else:
        print(f"  Within budget. ${budget - total} left.")


def main():
    """Run the Expense Tracker program."""
    print_banner()

    name = input("What's your name? ")
    tax_percent = get_number("Tax rate %? ")
    budget = get_number("Your budget? ")

    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()

        choice = input("Choose 1-4: ")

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