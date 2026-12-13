import random

def main():
    numberToGuess = random.randint(0,10)
    while True:
        try:
            n = int(input("what is n? "))
            if(n>0):
                numberToGuess = random.randint(1,n)
                break
        except ValueError:
            continue

    while True:
        try:
            guess = int(input("Guess: "))
            if(guess <= 0):
                continue
            if(guess < numberToGuess):
                print("Too small!")
            elif(guess > numberToGuess):
                print("Too large!")
            else:
                print("Just right!")
                exit(1)
        except ValueError:
            continue


main()