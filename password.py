import random
import string

def generate_password():

    print("\n===== PASSWORD GENERATOR =====")

    try:
        length = int(input("Enter password length: "))

        if length < 4:
            print("Password length must be at least 4!")
            return

        print("\nChoose Password Complexity:")
        print("1. Letters only")
        print("2. Letters and Numbers")
        print("3. Letters, Numbers and Symbols")

        choice = input("Enter your choice: ")

        if choice == "1":
            characters = string.ascii_letters

        elif choice == "2":
            characters = string.ascii_letters + string.digits

        elif choice == "3":
            characters = (
                string.ascii_letters
                + string.digits
                + string.punctuation
            )

        else:
            print("Invalid choice!")
            return

        password = ''.join(
            random.choice(characters) for i in range(length)
        )

        print("\nYour Generated Password:", password)

    except ValueError:
        print("Please enter a valid password length!")


generate_password()