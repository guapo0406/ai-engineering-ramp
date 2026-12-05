def main():
    answer = input("What is the answer to the Great Question of Life, the Universe and Everything?\nesponse: ")
    print(DeepThoughtResponse(answer))
def DeepThoughtResponse(input):
    match input.lower().strip():
        case "42" | "forty-two" | "forty two":
            return "Yes"
        case _:
            return "No"
main()