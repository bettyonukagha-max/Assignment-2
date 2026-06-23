# Function to validate username and password
def validate_credentials(username, password):

    errors = []

    # Username checks
    if len(username) < 6:
        errors.append("Username must be at least 6 characters.")

    if " " in username:
        errors.append("Username must not contain spaces.")

    if not username[0].isalpha():
        errors.append("Username must start with a letter.")

    # Password checks
    uppercase = 0
    lowercase = 0
    digits = 0
    special = 0

    for char in password:

        if char.isupper():
            uppercase += 1

        elif char.islower():
            lowercase += 1

        elif char.isdigit():
            digits += 1

        else:
            special += 1

    if len(password) < 8:
        errors.append("Password must be at least 8 characters.")

    if uppercase == 0:
        errors.append("Password needs an uppercase letter.")

    if lowercase == 0:
        errors.append("Password needs a lowercase letter.")

    if digits == 0:
        errors.append("Password needs a number.")

    if special == 0:
        errors.append("Password needs a special character.")

    if len(errors) == 0:
        return {"Valid": True, "Message": "Login details are valid."}

    else:
        return {"Valid": False, "Errors": errors}


# Function to generate suggestions
def generate_suggestions(password):

    print("Suggestions:")

    if len(password) < 8:
        print("- Make password at least 8 characters.")

    if not any(char.isupper() for char in password):
        print("- Add an uppercase letter.")

    if not any(char.islower() for char in password):
        print("- Add a lowercase letter.")

    if not any(char.isdigit() for char in password):
        print("- Add a number.")

    if password.isalnum():
        print("- Add a special character like @, #, $, !")


# Test Data
tests = [
    ("gift", "12345"),
    ("123gift", "Gift123"),
    ("gift user", "Gift@123"),
    ("Gift123", "gift123"),
    ("Sunday", "PASSWORD1"),
    ("GiftUser", "Gift@123")
]


# Run tests
for username, password in tests:

    print("\nUsername:", username)
    print("Password:", password)

    result = validate_credentials(username, password)

    if result["Valid"]:
        print("VALID")

    else:
        print("INVALID")

        for error in result["Errors"]:
            print("-", error)

        generate_suggestions(password)

    print("-" * 40)