# Expense Tracker

A menu-driven expense tracker that saves every expense to a CSV file, shows totals by category and by month, and imports a messy file while reporting every row it skips and why.

**Built for:** Workora Python Development, Task 2 (Expense Tracker with CSV Files)

![The tool running in a terminal](screenshot.png)

## What it does

- Adds an expense (date, category, amount, note) and saves it to expenses.csv with the csv module
- Loads the file at start-up, so earlier expenses are kept
- Shows totals by category and by month, with each one's share
- Reads amounts such as Rs 1,580 and dates in three formats
- Fixes misspelt categories such as Fod and Travl
- Imports a messy file, skips bad rows and copies, and reports how many were skipped and why

## Run it

1. Install Python 3.10 or newer.
2. Import the practice file: `python tracker.py --import data/python_expenses_messy_v1.csv`.
3. See the totals: `python tracker.py --totals`.
4. Use the menu to add your own expenses: `python tracker.py`.
5. Run the checks: `python check.py`.

## How I checked it

- `python check.py` runs the checks that came with the task.
- WRITE ONE OR TWO LINES ON WHAT ELSE YOU TESTED BY HAND.

## Screenshots

ADD A SCREENSHOT OF THE MENU (screenshot-menu.png) AND ONE OF THE TOTALS (screenshot.png), EACH WITH A ONE-LINE CAPTION.

## Sample data

expenses.csv holds the expenses imported from the made-up practice file and the ones I added. WRITE HOW MANY ROWS THE IMPORT KEPT AND SKIPPED, AND WHY.

## What this project taught me

WRITE TWO OR THREE SENTENCES IN YOUR OWN WORDS: WHAT WAS NEW, WHAT WAS HARD, WHAT YOU WOULD DO NEXT.
