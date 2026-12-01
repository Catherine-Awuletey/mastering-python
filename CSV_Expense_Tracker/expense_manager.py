
import csv
import os

FIELDS = ['Date', 'Description', 'Category', 'Amount']


def add_expense(expense):
    needs_header = (
        not os.path.exists('expenses.csv')
        or os.path.getsize('expenses.csv') == 0
    )

    with open('expenses.csv', 'a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if needs_header:
            writer.writeheader()

        writer.writerow(expense)

    print("Expense added successfully.")


def get_expenses():
    expenses = []

    if not os.path.exists('expenses.csv'):
        return expenses

    with open('expenses.csv', 'r', newline='') as file:
        reader = csv.DictReader(file)

        for row in reader:
            expenses.append(row)

    return expenses
