def main():
    word = input("word:")
    for c in word:
        char = c.lower()
        if(char != "a" and char!="e" and char!="i" and char!="o" and char!="u"):
            print(c, end='')
main()