# A simple password generator.
# Generates the password based on user preferences (length, numbers, special characters).

import string
import secrets

# Generates a password based on user preferences.
def generate(numbers=True, special_char=True):
    # Retrieves letters, digits and special characters from the string library.
    # Initializes them to the variables.
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    # Picks one random letter and stores it in required list
    required = [secrets.choice(letters)]
    # Adds a random digit/special character if the user chose yes.
    if numbers:
        required.append(secrets.choice(digits))
    if special_char:
        required.append(secrets.choice(special))

    # Full pool for remaining characters.
    characters = letters
    if numbers:
        characters += digits
    if special_char:
        characters += special

    min_length = len(required)

    # Checks if the length of the password is reasonable.
    while True:
        try:
            length = int(input("Enter the length of the password: "))
            if length < min_length:
                print("The password is too short, please enter a bigger number.")
                continue
            break
        except ValueError:
            print("Please enter a whole number (like 8 or 12).")

    # Adds random characters until the password reaches the chosen length.
    for _ in range(length - min_length):
        # Appends more characters to the required list.
        required.append(secrets.choice(characters))

    # Shuffles the list so the required characters don't start at the beginning each time.
    secrets.SystemRandom().shuffle(required)

    return "".join(required)

if __name__ == "__main__":
    # The user inputs their preference.
    # If the answer is "y" then the variables are set to True otherwise False.
    has_numbers = input("Would you like to include numbers?(y/n): ").lower() == "y"
    has_special = input("Would you like to include special characters?(y/n): ").lower() == "y"

    pwd = generate(has_numbers, has_special)
    print("The generated password is:", pwd)

