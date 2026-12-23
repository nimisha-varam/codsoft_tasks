
import string
import secrets

def create_password(size, level):

    if level == 1:
        letters = string.ascii_lowercase

    elif level == 2:
        letters = string.ascii_letters + string.digits

    else:
        letters = string.ascii_letters + string.digits + string.punctuation

    password = []

    if level == 1:
        password.append(secrets.choice(string.ascii_lowercase))

    elif level == 2:
        password.append(secrets.choice(string.ascii_letters))
        password.append(secrets.choice(string.digits))

    else:
        password.append(secrets.choice(string.ascii_lowercase))
        password.append(secrets.choice(string.ascii_uppercase))
        password.append(secrets.choice(string.digits))
        password.append(secrets.choice(string.punctuation))

    for i in range(size - len(password)):
        password.append(secrets.choice(letters))

    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


print("\n====================================")
print("         PASSWORD GENERATOR")
print("====================================")

while True:
    try:
        size = int(input("\nEnter password length (minimum 4): "))

        if size >= 4:
            break

        print("Please enter a length of at least 4.")

    except ValueError:
        print("Invalid input! Enter a number.")

while True:
    print("\nSelect Password Strength:")
    print("1. Low")
    print("2. Medium")
    print("3. Strong")

    try:
        level = int(input("\nEnter your choice: "))

        if level in (1, 2, 3):
            break

        print("Please choose 1, 2 or 3.")

    except ValueError:
        print("Invalid choice! Enter a number.")

while True:
    result = create_password(size, level)

    print("\n------------------------------------")
    print("Your Generated Password:")
    print(result)
    print("------------------------------------")

    again = input("\nGenerate another password? (yes/no): ").strip().lower()

    if again not in ("yes", "y"):
        print("\nThank you for using Password Generator!")
        break
