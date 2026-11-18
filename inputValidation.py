# Task 1: Write a function called validate_email(email).

# For now, it should check just TWO things:
# 1. The email contains an @ symbol.
# 2. The email contains a . (period).
# If both conditions are satisfied, return True. Otherwise, return False.

# Test with:
# cathy@gmail.com
# cathygmail.com
# cathy@gmailcom


# email = input("Enter your email address: ")

# def validate_email(email):
#     if "@" in email and "." in email:
#         return True
#     return False

# # Milestone 3: Strengthening our Email Validator
# # Now let's make our validation more meaningful.

# # We want to check a few additional things:
# # 1. The email shouldn't be empty.
# # 2. It shouldn't start with @.
# # 3. It must contain @.
# # 4. It must contain a period (.).
# # 5. The email shouldn't start or end with a period.
# # 6. There should be text between @ and the period.



def validate_email(email):
    # 1. Remove unnecessary spaces
    email = email.strip()

    # 2. Check for empty input
    if not email:
        print("Email cannot be empty.")
        return False

    # 3. Check for @ and .
    if "@" not in email or "." not in email:
        print("Email must contain @ and a period (.).")
        return False

    # 4. Check starting and ending characters
    if email.startswith("@") or email.endswith("."):
        print("Email cannot start with @ or end with a period.")
        return False

    # 5. Split email into local and domain parts
    email_parts = email.split("@")

    if len(email_parts) != 2:
        print("Email must contain exactly one @.")
        return False

    local_part = email_parts[0]
    domain_part = email_parts[1]

    # 6. Check that local and domain parts aren't empty
    if not local_part or not domain_part:
        print("Email must have text before and after @.")
        return False

    # 7. Split domain into name and TLD
    domain_parts = domain_part.split(".")

    if len(domain_parts) != 2:
        print("Domain must contain exactly one period.")
        return False

    domain_name = domain_parts[0]
    tld = domain_parts[1]

    # 8. Check that domain name and TLD aren't empty
    if not domain_name:
        print("There should be a text between @ and (.)")
        return False

    if not tld:
        print("Top-level domain cannot be empty.")
        return False

    # 9. All checks passed
    return True


# Get user input
email = input("Enter your email address: ")

# Validate email
if validate_email(email):
    print("Valid email address!")
else:
    print("Invalid email address.")
