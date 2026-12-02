password = input("Enter your password: ")
has_digit = False
has_upper = False
has_special = False

special_characters = "!@#$%^&*"
for char in password:
    if char.isdigit():
        has_digit = True
    elif char.isupper():
        has_upper = True
    elif char in special_characters:
        has_special = True

if len(password) >= 8 and has_digit and has_upper and has_special:
    print("Strong password")
else:
    print("Weak password")

    if len(password) < 8:
        print("Password must be at least 8 characters long")
    if not has_digit:
        print("Password must contain at least one digit")
    if not has_upper:
        print("Password must contain at least one uppercase letter")
    if not has_special:
        print("Password must contain at least one special character (!@#$%^&*)")            