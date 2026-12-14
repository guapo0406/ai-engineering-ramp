def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) > 6 or len(s) <2:
        return False

    #begins with 2 characters, is alphanumeric only
    first2 = s[0:2]
    if not s.isalnum() or not first2.isalpha():
        return False

    #check if there are numbers in the middle
    decsearch = "".join([letter for letter in s if letter.isdecimal()])
    if(decsearch.isdecimal()):
        if (not s.endswith(decsearch)):
            return False

        if(decsearch.startswith('0')):
            return False

    
   
    return True


if __name__ == "__main__":
    main()