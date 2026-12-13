months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]
def main():
    while True:
        date = input("Date: ")
        try:
            if('/' in date):
                dateparts = [int(part) for part in date.split('/')]
                month = dateparts[0]
                day = dateparts[1]
            else:
                dateparts = date.split(' ')
                month = months.index(dateparts[0])+1
                if(dateparts[1].find(',') < 0):
                    continue
                else:
                    day = int(dateparts[1].replace(',',''))
        except ValueError:
            continue

        if(0 < month <=12 and 0 < day <= 31):
            print(f"{dateparts[2]}-{month:02}-{day:02}")
        else:
            continue

        

        break

main()
        