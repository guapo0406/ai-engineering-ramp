def main():
    
    x = float(input("First Num: "))
    y = float(input("Second Num: "))
    added = round(x+y)
    divided = x/y
    print(f"1. added: {added:,}")
    print(f"2. divided: {divided:2f}")
    print(f"3. x squared is: {square(x):.0f}")

def square(n):
    return n ** 2

main()