def main():
    time = input("What time is it?\nResponse: ")
    timeconverted = convert(time)
    if(7.0 <= timeconverted <= 8.0):
        print("breakfast time")
    elif(12 <= timeconverted <=13):
        print("lunch time")
    elif(18 <= timeconverted <=19):
        print("dinner time")
    else:
        print('')

def convert(time):
    offset=0
    if(time.endswith(("a.m.", "p.m", "pm","am")) ):
        offset=12
        hours, minutes = time.split(' ')[0].split(':')
    else:
        hours, minutes = time.split(':')
       
    hours = float(hours) + offset
    minutes = float(minutes)

    # convert to a float e.g. 18.50 = 6:30
    return hours + float(minutes)/60



if __name__ == "__main__":
    main()