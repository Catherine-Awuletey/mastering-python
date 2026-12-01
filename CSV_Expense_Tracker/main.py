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




from expense_manager import add_expense, get_expenses
from reports import calculate_total_expenses

# Collect expense details
expenseDate = input('Enter your date: ')
expenseDescription = input('Enter your description: ')
expenseCategory = input('Enter your expense category: ')
expenseAmount = float(input('Enter your expense amount: '))


# Create an expense dictionary
expense = {
    'Date': expenseDate,
    'Description': expenseDescription,
    'Category': expenseCategory,
    'Amount': expenseAmount
}


# Save the expense using our module
add_expense(expense)


# Retrieve all expenses
expenses = get_expenses()

total_expense = 0

print("\nYour expenses:")

for row in expenses:
    print(row)

total_expense = calculate_total_expenses(expenses)


print(f"\nYour total expenses are: {total_expense:.2f}")
