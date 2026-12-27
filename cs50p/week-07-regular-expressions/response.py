from validator_collection import checkers, errors

def main():
    email = input("What is your email address? ")
    isValid = "Valid" if checkers.is_email(email) else "Invalid"
    print(isValid)

if __name__ == "__main__":
    main()