def main():
    response = input("Tell me the message")
    print(convert(response))

def convert(input):
    converted = input.replace(":)", "\N{SLIGHTLY SMILING FACE}").replace(":(", "\N{SLIGHTLY FROWNING FACE}")
    return converted

main()
