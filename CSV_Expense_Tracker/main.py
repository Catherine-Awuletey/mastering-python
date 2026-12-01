# expenseDate = input('Enter your date: ')
# expenseDescription = input('Enter your descriptiion: ')
# expenseCategory = input('Enter your expense category: ')
# expenseAmount = int(input('Enter your expense amount: '))

# total_expense = 0
# Amount = 0

# import csv

# with open('expenses.csv', 'a', newline='') as csvfile:
#     fields = ['Date', 'Description', 'Category', 'Amount']
#     writer = csv.DictWriter(csvfile, fieldnames=fields)
#     writer.writeheader()
#     writer.writerow({'Date': expenseDate, 'Description': expenseDescription, 'Category': expenseCategory, 'Amount': expenseAmount})
    
# with open('expenses.csv', 'r', newline='') as csvfile:
#     reader = csv.DictReader(csvfile, delimiter=' ')
#     for row in reader:
#         print(row)
    
#     reader = csv.DictReader(csvfile, delimiter=' ')
#     for row[Amount] in reader:
#         total_expense += int(row['Amount'])


# print(f"Your total expenses is: {total_expense}")        



import csv
import os

expenseDate = input('Enter your date: ')
expenseDescription = input('Enter your description: ')
expenseCategory = input('Enter your expense category: ')
expenseAmount = float(input('Enter your expense amount: '))

total_expense = 0

fields = ['Date', 'Description', 'Category', 'Amount']

# Check whether the file needs a header
needs_header = not os.path.exists('expenses.csv') or os.path.getsize('expenses.csv') == 0

# Save the expense
with open('expenses.csv', 'a', newline='') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields)

    if needs_header:
        writer.writeheader()

    writer.writerow({
        'Date': expenseDate,
        'Description': expenseDescription,
        'Category': expenseCategory,
        'Amount': expenseAmount
    })

# Read expenses and calculate the total
with open('expenses.csv', 'r', newline='') as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        print(row)
        total_expense += float(row['Amount'])

print(f"Your total expenses are: {total_expense:.2f}")

