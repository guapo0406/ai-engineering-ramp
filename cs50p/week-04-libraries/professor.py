import random

ERROR_LABEL = "EEE"
def main():
    score = 0
    try:
        level = get_level()
    except ValueError:
        print(ERROR_LABEL)

    for i in range(0,10):
        x = generate_integer(level)
        y = generate_integer(level)
        answer = x + y
        isCorrect = False
        for j in range(0,3):
            try:
                response = int(input(f"{x} + {y} = "))
            except:
                print(ERROR_LABEL)
            if(answer == response):
                score += 1
                isCorrect = True
                break
            else:
                print(ERROR_LABEL)
        if(not isCorrect):
            print(f"{x} + {y} = {answer}")
    print(f"Score: {score}")


    
    
    

    


def get_level():
        while True:
            try:
                level = int(input("Level: "))
            except ValueError:
                continue
            if(not level in (1,2,3)):
                continue
            return level


def generate_integer(level):
    if(not level in (1,2,3)):
        raise ValueError
    
    if(level == 1):
        start = 0
        stop = 9
    elif(level == 2):
        start = 10
        stop = 99
    elif(level == 3):
        start = 100
        stop = 999
    
    return random.randint(start,stop)
    


if __name__ == "__main__":
    main()