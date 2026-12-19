import sys
import csv

def main():
    if(len(sys.argv) < 3):
        sys.exit("Too few command-line arguments")
    if(len(sys.argv) > 3):
        sys.exit("Too many command-line arguments")
    if(not sys.argv[1].endswith('.csv') or not sys.argv[2].endswith('.csv')):
        sys.exit("Not a CSV file")

    try:
        with open(sys.argv[1], mode="r" ) as readfile, open(sys.argv[2], mode="w") as writefile:
            reader = csv.DictReader(readfile)
            writer = csv.DictWriter(writefile,["first", "last", "house"])
            writer.writeheader()

            for r in reader:
                lastname, firstName = r["name"].split(',')
                writer.writerow(
                    {
                        "first": firstName.strip(),
                        "last": lastname.strip(),
                        "house": r["house"]
                    }
                )
    except FileNotFoundError:
        sys.exit(f"could not read {sys.argv[1]}")

        

main()