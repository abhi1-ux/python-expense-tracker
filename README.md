# Python Expense Tracker

A command-line app for recording daily spending and seeing where the money goes. Data is saved locally in a CSV file.

## Features
- Add expenses with a category, description, amount and date
- View all expenses, sorted by date
- View expenses in one category
- See totals per category and overall spending
- Input validation, and damaged CSV rows are skipped with a warning

## Technologies Used
- Python 3.8+
- Standard library only: `csv`, `datetime`, `decimal`, `pathlib`

## Installation
1. Install Python 3.8 or newer.
2. Download or clone this repository.
3. Open a terminal in the `01-python-expense-tracker` folder.

There are no third-party packages, so no `requirements.txt` is needed.

## Usage
```bash
python expense_tracker.py
```
On macOS or Linux, you may need `python3` instead of `python`.

To try it with example data, copy the sample file first. This replaces any existing `expenses.csv`.
```bash
cp sample_expenses.csv expenses.csv      # macOS / Linux
copy sample_expenses.csv expenses.csv    # Windows
```

## Example Output
Option 4 (Show totals) with the sample data:
```
Spending by category
------------------------
Education          30.00
Food               30.75
Transport          20.00
------------------------
TOTAL              80.75
```

## What I Learned
- Reading and writing CSV files
- Splitting a program into small functions
- Validating user input and handling errors
- Why `Decimal` is better than `float` for money

## Possible Future Improvements
- Edit and delete expenses
- Monthly summaries and budget limits
- Automated tests
- A graphical or web interface
