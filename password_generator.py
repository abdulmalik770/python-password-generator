import random
import string

def generate_password(length, use_upper, use_numbers, use_symbols):

    characters = string.ascii_lowercase

    if use_upper:
        characters += string.ascii_uppercase

    if use_numbers:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    password = ''.join(random.choice(characters) for i in range(length))
    
    return password


print("Secure Password Generator")

length = int(input("Enter password length: "))

upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
numbers = input("Include numbers? (y/n): ").lower() == 'y'
symbols = input("Include symbols? (y/n): ").lower() == 'y'

password = generate_password(length, upper, numbers, symbols)

print("Generated Password:", password)