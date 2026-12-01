import csv

def calculate_total_expenses(expenses):
    total = sum(float(expense['Amount']) for expense in expenses)
    return total
