"""A simple command-line expense tracker that saves data to a CSV file."""

import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

# Keep the data file next to this script, wherever the script is run from.
DATA_FILE = Path(__file__).parent / "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Transport", "Bills", "Shopping", "Education", "Other"]
MAX_AMOUNT = Decimal("1000000000")


def parse_amount(text):
    """Turn text into a positive amount with 2 decimals, or raise ValueError."""
    try:
        amount = Decimal(text.strip())
    except InvalidOperation:
        raise ValueError("Please enter a number, for example 12.50")

    if not amount.is_finite() or amount <= 0 or amount >= MAX_AMOUNT:
        raise ValueError("Amount must be above 0 and below 1,000,000,000")

    amount = amount.quantize(Decimal("0.01"))
    if amount == 0:
        raise ValueError("Amount must be at least 0.01")
    return amount


def parse_date(text):
    """Return a date as YYYY-MM-DD. An empty value means today."""
    text = text.strip()
    if not text:
        return date.today().isoformat()
    try:
        return date.fromisoformat(text).isoformat()
    except ValueError:
        raise ValueError("Use the format YYYY-MM-DD, for example 2027-01-15")


def load_expenses():
    """Read all valid expenses from the CSV file."""
    if not DATA_FILE.exists():
        return []

    expenses = []
    # "utf-8-sig" also handles files that were saved by Excel.
    with open(DATA_FILE, newline="", encoding="utf-8-sig") as file:
        for row_number, row in enumerate(csv.DictReader(file), start=2):
            try:
                expenses.append({
                    "date": parse_date(row["date"]),
                    "category": row["category"].strip(),
                    "description": row["description"].strip(),
                    "amount": parse_amount(row["amount"]),
                })
            except (KeyError, ValueError, AttributeError):
                # A damaged row should not crash the whole program.
                print(f"Warning: skipped invalid row {row_number} in {DATA_FILE.name}")
    return expenses


def save_expense(expense):
    """Add one expense to the end of the CSV file."""
    is_new_file = not DATA_FILE.exists() or DATA_FILE.stat().st_size == 0
    # A hand-edited file may not end with a new line.
    needs_newline = not is_new_file and not DATA_FILE.read_bytes().endswith(b"\n")

    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        if needs_newline:
            file.write("\n")
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if is_new_file:
            writer.writeheader()
        writer.writerow(expense)


def ask_until_valid(prompt, parser):
    """Keep asking until the parser accepts the answer."""
    while True:
        try:
            return parser(input(prompt))
        except ValueError as error:
            print(error)


def parse_category(text):
    """Convert a menu number into a category name."""
    choices = {str(number): name for number, name in enumerate(CATEGORIES, start=1)}
    if text.strip() not in choices:
        raise ValueError(f"Choose a number from 1 to {len(CATEGORIES)}")
    return choices[text.strip()]


def parse_description(text):
    """Make sure the description is not empty."""
    if not text.strip():
        raise ValueError("Description cannot be empty")
    return text.strip()


def add_expense():
    print("\nCategories:")
    for number, name in enumerate(CATEGORIES, start=1):
        print(f"  {number}. {name}")

    expense = {
        "category": ask_until_valid("Category number: ", parse_category),
        "description": ask_until_valid("Description: ", parse_description),
        "amount": ask_until_valid("Amount: ", parse_amount),
        "date": ask_until_valid("Date (YYYY-MM-DD, Enter for today): ", parse_date),
    }
    save_expense(expense)
    print("Expense saved.")


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print(f"\n{'Date':<12}{'Category':<12}{'Amount':>12}  Description")
    print("-" * 60)
    for item in sorted(expenses, key=lambda item: item["date"]):
        print(f"{item['date']:<12}{item['category']:<12}"
              f"{item['amount']:>12,.2f}  {item['description']}")


def view_by_category(expenses):
    name = ask_until_valid(
        "Category (" + ", ".join(
            f"{number}={category}"
            for number, category in enumerate(CATEGORIES, start=1)
        ) + "): ",
        parse_category,
    )
    view_expenses([item for item in expenses if item["category"] == name])


def calculate_totals(expenses):
    """Return a dictionary of category name -> total spent."""
    totals = {}
    for item in expenses:
        category = item["category"]
        totals[category] = totals.get(category, 0) + item["amount"]
    return totals


def show_totals(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    totals = calculate_totals(expenses)
    print("\nSpending by category")
    print("-" * 24)
    for category, total in sorted(totals.items()):
        print(f"{category:<12}{total:>12,.2f}")
    print("-" * 24)
    print(f"{'TOTAL':<12}{sum(totals.values()):>12,.2f}")


def main():
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View by category")
        print("4. Show totals")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        try:
            if choice == "1":
                add_expense()
            elif choice == "2":
                view_expenses(load_expenses())
            elif choice == "3":
                view_by_category(load_expenses())
            elif choice == "4":
                show_totals(load_expenses())
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Please choose 1-5.")
        except (OSError, UnicodeError, csv.Error) as error:
            print(f"Could not read or write the data file: {error}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
