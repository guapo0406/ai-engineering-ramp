def main():
    greeting=input("I just walked into a bank and what does the staff say?\nGreeting: ")
    greetingSanitized = greeting.strip().casefold()
    if greetingSanitized.startswith("hello"):
        print("$0")
    elif greetingSanitized.startswith('h'):
        print('$20')
    else:
        print('$100')

main()