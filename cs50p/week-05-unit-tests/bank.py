def main():
    greeting=input("I just walked into a bank and what does the staff say?\nGreeting: ")
    v = value(greeting)
    print(f"${v:.2f}")
    

def value(greeting):
    greetingSanitized = greeting.strip().casefold()
    if greetingSanitized.startswith("hello"):
           return 0
    elif greetingSanitized.startswith('h'):
        return 20
    else:
        return 100

if __name__ == "__main__":
    main()