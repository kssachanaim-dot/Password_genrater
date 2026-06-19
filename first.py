import random
import string


def generate_password(length: int = 12) -> str:
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))


def main() -> None:
    try:
        length = int(input("Enter password length (8-32): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if length < 8 or length > 32:
        print("Password length must be between 8 and 32.")
        return

    password = generate_password(length)
    print("Generated password:", password)
    print("Thanku")


if __name__ == "__main__":
    main()
