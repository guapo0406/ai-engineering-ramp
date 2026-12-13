import emoji

def main():
    response = input("Input: ")
    print(emoji.emojize(response, language='alias'))

main()
