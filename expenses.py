"""expenses.py: reading, checking, saving and adding up expenses.

An expense is a dictionary with four keys, the same as the four columns of the CSV file:
    {'date': '2026-08-01', 'category': 'Bills', 'amount': 1580.0, 'note': 'Gas cylinder'}
Dates are kept as text in the form YYYY-MM-DD: it sorts in date order, and date[:7] is the month.

Done for you: the categories, the fixes for misspelt categories, check_row() and copy_key().
Yours: TODO 1 to TODO 6. Run "python check.py" after each one.
"""
from __future__ import annotations

import csv
import math
from datetime import datetime
from pathlib import Path

FIELDS = ['date', 'category', 'amount', 'note']        # the columns of every expenses file, in this order

CATEGORIES = ['Bills', 'Entertainment', 'Food', 'Groceries', 'Health', 'Rent', 'Shopping', 'Travel']

# Spellings found in the messy practice file, and the category each one means. Keys are lowercase.
CATEGORY_FIXES = {
    'bill': 'Bills', 'utilities': 'Bills',
    'entertainmnt': 'Entertainment',
    'fod': 'Food',
    'grocery': 'Groceries', 'grocries': 'Groceries',
    'medical': 'Health',
    'shoping': 'Shopping',
    'transport': 'Travel', 'travl': 'Travel',
}

DATE_FORMATS = ['%Y-%m-%d', '%d/%m/%Y', '%d %b %Y']      # 2026-08-05, 05/08/2026 (day first), 5 Aug 2026


# ------------------------------------------------------------------------------ TODO 1: amounts
def parse_amount(text: str) -> float:
    """Parse an amount string into a positive float."""

    if text is None:
        raise ValueError("amount is blank")

    cleaned = text.strip()

    if not cleaned:
        raise ValueError("amount is blank")

    cleaned = cleaned.replace(",", "").replace("₹", "").strip()

    upper = cleaned.upper()

    if upper.startswith("INR"):
        cleaned = cleaned[3:].strip()
    elif upper.startswith("RS."):
        cleaned = cleaned[3:].strip()
    elif upper.startswith("RS"):
        cleaned = cleaned[2:].strip()

    try:
        amount = float(cleaned)
    except ValueError:
        raise ValueError(f"amount '{text.strip()}' is not a number")

    import math

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("amount must be more than 0")

    return amount

# ------------------------------------------------------------------------------ TODO 2: dates
def parse_date(text: str) -> str:
    """Parse supported date formats into YYYY-MM-DD."""

    cleaned = text.strip()

    for date_format in DATE_FORMATS:
        try:
            parsed_date = datetime.strptime(cleaned, date_format)
            return parsed_date.strftime("%Y-%m-%d")
        except ValueError:
            continue

    raise ValueError(f"date '{text.strip()}' is not a valid date")
# ------------------------------------------------------------------------------ TODO 3: categories
def clean_category(text: str) -> str:
    """' food ', 'FOOD' or 'Fod' -> 'Food': ignore case and spaces around, then use CATEGORY_FIXES for
    spellings that are not a category's own name. Anything else raises ValueError:
        "category 'Pets' is not one of the categories" """
    cleaned = text.strip().lower()

    for category in CATEGORIES:
        if category.lower() == cleaned:
            return category

    if cleaned in CATEGORY_FIXES:
        return CATEGORY_FIXES[cleaned]

    raise ValueError(
        f"category {text.strip()!r} is not one of the categories"
    )


def check_row(row: dict) -> dict:
    """One row as csv.DictReader gives it (every value is text) -> a clean expense. Done for you.
    The first problem found raises ValueError, so a row is either fully clean or not used at all."""
    return {'date': parse_date(row.get('date')),
            'category': clean_category(row.get('category')),
            'amount': parse_amount(row.get('amount')),
            'note': (row.get('note') or '').strip()}


def copy_key(expense: dict) -> tuple:
    """What makes two expenses the same: date, category, amount and note. Done for you."""
    return expense['date'], expense['category'], round(expense['amount'], 2), expense['note'].lower()


# ------------------------------------------------------------------------------ TODO 4: the expenses file
def save_expense(path: Path, expense: dict):
    """Add one expense to the end of the CSV file at path, with the csv module.
    A new (or empty) file gets the header line first. Write the amount with two decimal places."""
    path.parent.mkdir(parents=True, exist_ok=True)

    file_exists = path.exists() and path.stat().st_size > 0

    with path.open('a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            'date': expense['date'],
            'category': expense['category'],
            'amount': f"{expense['amount']:.2f}",
            'note': expense['note']
        })


def load_expenses(path: Path) -> list[dict]:
    """Every expense saved in the CSV file at path, in file order, with each amount as a float.
    A file that does not exist yet means no expenses: return an empty list."""
    if not path.exists():
        return []

    expenses = []

    with path.open('r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)

        for row in reader:
            expenses.append({
                'date': row['date'],
                'category': row['category'],
                'amount': float(row['amount']),
                'note': row['note']
            })

    return expenses


# ------------------------------------------------------------------------------ TODO 5: totals
def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    totals = {}

    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    sorted_totals = sorted(
        totals.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return {
        category: round(total, 2)
        for category, total in sorted_totals
    }
def totals_by_month(expenses: list[dict]) -> dict[str, float]:
    totals = {}

    for expense in expenses:
        month = expense["date"][:7]
        totals[month] = totals.get(month, 0) + expense["amount"]

    return {
    month: round(total, 2)
    for month, total in sorted(totals.items())
}


# ------------------------------------------------------------------------------ TODO 6: importing a messy file
def import_rows(path: Path, existing: list[dict]) -> tuple[list[dict], list[tuple[int, str]]]:
    """Read a messy CSV file and return (new, skipped)."""
    new = []
    skipped = []
    seen = set()
    existing_keys = {copy_key(e) for e in existing}

    with path.open('r', newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)

        for line_number, row in enumerate(reader, start=2):
            try:
                expense = check_row(row)
            except ValueError as error:
                skipped.append((line_number, str(error)))
                continue

            key = copy_key(expense)

            if key in seen:
                skipped.append((line_number, 'copy of an earlier row'))
                continue

            if key in existing_keys:
                skipped.append((line_number, 'already in the expenses file'))
                continue

            seen.add(key)
            new.append(expense)

    return new, skipped