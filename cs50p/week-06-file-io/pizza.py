import sys
import tabulate
import csv

def main():
    if(len(sys.argv) == 1):
        sys.exit("Too few command-line arguments")
    if(len(sys.argv) > 2):
        sys.exit("Too many command-line arguments")
    if(not sys.argv[1].endswith('.csv')):
        sys.exit("Not a CSV file")
        


    try:
        with open(sys.argv[1]) as file:
            contents = csv.DictReader(file)
            print(tabulate.tabulate(contents, headers="keys", tablefmt="grid"))

    except FileNotFoundError:
        exit('File does not exist')


        

main()