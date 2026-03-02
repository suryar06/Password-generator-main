import random
import string

def generate_password(length=12):
    if length < 4:
        return "Password length should be at least 4"

    # Declaring Character sets
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    # verify at least one character from each set
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest of the password
    all_chars = letters + digits + symbols
    password += random.choices(all_chars, k=length - 3)

    # Shuffle to prevent predictable patterns
    random.shuffle(password)

    return ''.join(password)

# Example usage
if __name__ == "__main__":
    try:
        user_length = int(input("Enter desired password length: "))
        pwd = generate_password(user_length)
        print(f"Generated Password: {pwd}")
    except ValueError:
        print("Please enter a valid number.")

print("******Password is generated succesasfully*******")
 
