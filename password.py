import re

def check_password(password):
    # Criteria checks
    if len(password) < 6 or len(password) > 12:
        return False
    if not re.search("[a-z]", password):
        return False
    if not re.search("[A-Z]", password):
        return False
    if not re.search("[0-9]", password):
        return False
    if not re.search("[$#@]", password):
        return False
    return True

# Input: comma-separated passwords
passwords = input("Enter passwords separated by comma: ").split(",")

valid_passwords = [p for p in passwords if check_password(p)]
print(",".join(valid_passwords))