import random
import string

def generate_password(length):
    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_characters = string.punctuation

    # Combine all character sets
    all_characters = lowercase + uppercase + digits + special_characters

    # Generate random password
    password = ''.join(random.choice(all_characters) for _ in range(length))
    
    return password

# --- User Input ---
try:
    length = int(input("Enter the desired password length: "))
    
    if length <= 0:
        print("Password length must be greater than 0.")
    else:
        password = generate_password(length)
        print("\nGenerated Password:", password)

except ValueError:
    print("Please enter a valid number.")
