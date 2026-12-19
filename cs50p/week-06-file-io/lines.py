import sys

def main():
    if(len(sys.argv) == 1):
        sys.exit("Too few command-line arguments")
    if(len(sys.argv) > 2):
        sys.exit("Too many command-line arguments")
    if(not sys.argv[1].endswith('.py')):
        sys.exit("Not a Python file")
        


    try:
        with open(sys.argv[1]) as file:
            contents = file.readlines()
    except FileNotFoundError:
        exit('File does not exist')

    codeCount = len(contents)
    for l in contents:
        if(l.isspace() or l.lstrip()=="" or l.lstrip().startswith('#')):
            codeCount -= 1
    print(codeCount)
        

main()