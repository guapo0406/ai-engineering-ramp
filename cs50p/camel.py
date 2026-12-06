def main():
    camelVar = input("provide a variable in camel case:\nResponse:")
    snake_case = []
    for c in camelVar:
        if(c.isupper()):
            print("_" + c.lower(), end="")
        else:
            print(c, end="")
    print()

main()