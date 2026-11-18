# Today's mini project: Name Formatter
# 1. Asks a user for their full name.
# 2. Removes unnecessary spaces.
# 3. Formats the name correctly.
# 4. Displays a welcome message.
# Example:
# Enter your full name:    cATHERINE awULETEY

# Hello, Catherine Awuletey!
# Welcome to Python.

name = input("Enter your full name: ")
# Remove unnecessary spaces and capitalize the first letter of each name
name = name.strip().title()
# Display a welcome message
print(f"Hello, {name}!")
print("Welcome to Python.")



