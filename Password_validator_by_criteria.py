import re

# Function to check if a password is valid
def is_valid_password(password):
    # Check the length of the password
    if 6 <= len(password) <= 12:
        # Check for lowercase, uppercase, digit and special character
        if re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[$#@])", password):
            return True
    return False

# Accept comma-separated passwords from the user
passwords = input("Enter passwords separated by commas: ").split(',')

# List to store valid passwords
valid_passwords = []

# Check each password
for psw in passwords:
    psw = psw.strip()   # remove extra spaces
    if is_valid_password(psw):
        valid_passwords.append(psw)

# Print the result
if valid_passwords:
    print("Valid passwords:", ','.join(valid_passwords))
else:
    print("No valid password found")
