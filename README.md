# workora-python-expense-tracker
A Python-based Personal Expense Tracker that allows users to add and manage expenses, store records using CSV files, calculate category-wise and monthly spending totals, and import messy expense data with validation and duplicate prevention.
Personal Expense Tracker using Python

Project Overview

The Personal Expense Tracker is a Python-based application developed as part of the Workora Python Development Task 2.

The application helps users manage their daily expenses by recording expense details, storing them in CSV files, calculating spending totals, and importing expense records from messy CSV data.

It uses Python's built-in CSV module for handling expense records and provides data validation to ensure accurate expense management.

Features

- Add new expenses with date, category, amount, and note.
- Store expense records in a CSV file.
- Load previously saved expenses when the application starts.
- Calculate total expenses category-wise.
- Calculate total expenses month-wise.
- Import expense records from a messy sample CSV file.
- Validate dates, categories, and amounts.
- Skip invalid records and report the reasons.
- Prevent duplicate expense imports.
- Save expense amounts with two decimal places.

Technologies Used

- Python 3
- CSV Module
- Datetime Module
- Pathlib Module
- Standard Python Libraries

Project Structure

python-expense-tracker/
│
├── expenses.py
├── check.py
├── README.md
├── START-HERE.txt
├── expenses.csv
├── screenshots/
│   ├── main-menu.png
│   ├── category-totals.png
│   └── monthly-totals.png
│
└── Original sample CSV file from the task kit

Note: Keep the original sample CSV filename supplied in the Workora task kit. The expenses.csv file is the application's saved expense data and may be created when the application runs.

Installation and Setup

1. Download or clone the repository.
2. Open the project folder in Visual Studio Code.
3. Make sure Python is installed.
4. Open the VS Code terminal.
5. Run the application:

python expenses.py

On Windows, you can also use:

py expenses.py

Follow the application's displayed instructions and menu to use its features.

Running the Tests

The project includes a checker file to verify the implementation.

Run:

python check.py

The completed implementation successfully passed all 15 out of 15 checker tests.

Testing and Validation

The following functionalities were tested:

1. Expense amount parsing and validation.
2. Date parsing and supported date formats.
3. Category cleaning and validation.
4. Saving expense records into CSV files.
5. Calculating category-wise expense totals.
6. Calculating month-wise expense totals.
7. Importing messy CSV records.
8. Skipping invalid records and reporting reasons.
9. Preventing duplicate imports.

Screenshots

Add actual screenshots of the running application in the screenshots folder.

Main Menu

"Main Menu" (screenshots/main-menu.png)

Category-wise Expense Totals

"Category Totals" (screenshots/category-totals.png)

Monthly Expense Totals

"Monthly Totals" (screenshots/monthly-totals.png)

Replace these image paths if your screenshot filenames are different.

Expected Outcome

The application provides a simple way to record, organize, analyze, and import personal expense data using Python and CSV files.

It demonstrates file handling, data validation, exception handling, dictionaries, functions, and CSV data processing.

Author

Shravani Pardeshi

Project

Workora Python Development Task 2

Conclusion

This project demonstrates the practical implementation of Python programming concepts through a personal expense management application. It provides expense recording, CSV file management, spending analysis, and data import functionality.
