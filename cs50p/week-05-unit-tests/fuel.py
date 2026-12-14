

def main():
    percent = getPct()
    print(gauge(percent))

def getPct():
    while True:
        fraction = input("Fraction: ")
        try:
            pct = convert(fraction)      
        except (ZeroDivisionError, ValueError) as error:
            print(f"Error: {error}")
            continue
        return int(round(pct, 2) * 100)
            
def convert(fraction):
    x, y =fraction.split('/')
    x = int(x)
    y = int(y)

    if(y<0 or x<0):
        raise ValueError
    if(y == 0):
        raise ZeroDivisionError("denominator cannot be 0")
    if(x > y):
         raise ValueError("x needs to be less than y")     
    
    return int((x/y) * 100) #will raise division by zero error if y = 0

def gauge(percentage):
    if(percentage >=99):
        return "F"
    elif(percentage <=1):
        return "E"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()