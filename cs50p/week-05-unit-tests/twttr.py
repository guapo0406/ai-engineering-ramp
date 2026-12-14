import sys

def main():
    word = input("word:")
    if(not word.isalpha()):
        sys.exit(0)
    print(shorten(word))
    
def shorten(word):
    newWordArr = []
    for i in range(0,len(word)): 
        if(not word[i].lower() in "aeiou" ):
            newWordArr.append(word[i])
            continue
    return "".join(newWordArr)

if __name__ == "__main__":
    main()