# Requirements:
# 1. Ask the user for the first number.
# 2. Ask for the second number.
# 3. Divide the first number by the second.
# 4. Handle ValueError if the user enters something that isn't a valid number.
# 5. Handle ZeroDivisionError if the second number is zero.
# 6. Use else to display the result when successful.


try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    result = num1 / num2
except ValueError:
    print("Invalid input. Please enter a valid number.")
except ZeroDivisionError:
    print("Division by zero is not allowed.")
else:
    print(f"The result is: {result}")
finally:
    print("Thank you for using the division program.")    
