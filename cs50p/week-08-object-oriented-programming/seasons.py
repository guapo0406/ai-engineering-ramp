from datetime import date, timedelta
import sys
import inflect

def main():
        p = inflect.engine()
        dob = input("Date of birth: ")
        try:
             age = get_birthdate(dob)
        except ValueError:
             sys.exit("Invalid date")

        totalMinutes = int(age.total_seconds() / 60)
        print(f'{p.number_to_words(totalMinutes, andword='').capitalize()} minutes')


def get_birthdate(dob):
    try:
        year, month, day = map(int, dob.split('-'))
        birthdate = date(year, month, day)
    except ValueError:
        raise ValueError("Invalid date")
      
    if(date.today() <= birthdate):
        raise ValueError("Invalid date")

    return date.today() - birthdate
      

if __name__ == "__main__":
    main()