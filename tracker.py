# Expense Tracker - Installment 4: The Tracker Makes Decisions
# Author: Aliejer C. Tortillas
# Description: Console-based expense tracker with tax and budget.

print("=" * 40)
print("EXPENSE TRACKER".center(40))
print("Make Every Peso Count".center(40))
print("=" * 40)

print("\nWelcome! Track your expenses with ease.\n")

print("MAIN MENU")
print("[1] Add Expense".center(20) + "\t\t(coming soon)")
print("[2] View All Expenses".center(25) + "\t(coming soon)")
print("[3] Show Total Spent".center(23) + "\t\t(coming soon)")
print("[4] Exit".center(11) + "\t\t\t(coming soon)\n")

name = input("What's your name: ")
print(f"Welcome, {name}! Let's log two expenses.\n")

item1 = input("First expense? ")
amount1 = float(input("Amount? $"))

if amount1 > 200:
    print("  Huge expense - are you sure?")
elif amount1 > 100:
    print("  Big expense.")
elif amount1 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")

item2 = input("\nSecond expense? ")
amount2 = float(input("Amount? $"))

if amount2 > 200:
    print("  Huge expense - are you sure?")
elif amount2 > 100:
    print("  Big expense.")
elif amount2 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")

if amount1 > 100 and amount2 > 100:
    print("  Two big expenses in a row - slow down!")

subtotal = 0
subtotal += amount1
subtotal += amount2

average = subtotal / 2

tax_percent = int(input("\nTax rate %: "))
tax = subtotal * (tax_percent / 100)

total = subtotal + tax

budget = float(input("Your budget: $"))
over_budget = total > budget
left = budget - total

print("\n")
print("-" * 40)
print("SUMMARY")
print(f"\t- {item1}\t\t${amount1}")
print(f"\t- {item2}\t\t${amount2}")
print(f"Subtotal:\t\t${subtotal}")
print(f"Average:\t\t${average}")
print(f"Tax ({tax_percent}%):\t\t${tax}")
print(f"Grand Total:\t\t${total}")

if over_budget:
    print(f"Over budget by ${total - budget}!")
elif total > (budget * 0.90):
    print(f"Careful: only ${budget - total} left.")
else:
    print(f"Within budget. ${budget - total} left.")

print("-" * 40)
print("Made by: Aliejer C. Tortillas | Installment 4")