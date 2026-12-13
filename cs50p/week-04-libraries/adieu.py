import inflect

p = inflect.engine()
def main():
    names = []
    while(True):
        try:
            name = input("Name: ")
            if(name != ''):
                names.append(name.strip())
        except EOFError:
            print()
            break

    print(f"Adieu, adieu, to {p.join(names)}")


main()
