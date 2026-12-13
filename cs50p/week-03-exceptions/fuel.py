def main():
    percent = getPct()
    if(percent >=99):
        print("F")
    elif(percent <=1):
        print("E")
    else:
        print(f"{percent}%")

def getPct():
    while True:
            try:
                x, y =input("Fraction: ").split('/')
                x = int(x)
                y = int(y)
                pct = x/y
                if(0 <= pct <= 1):
                    break
            except (ZeroDivisionError, ValueError) as error:
                print(f"Error: {error}")
                continue
    return int(round(pct, 2) * 100)
            
main()