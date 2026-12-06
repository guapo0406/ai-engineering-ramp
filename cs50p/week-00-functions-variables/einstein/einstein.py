SPEED_OF_LIGHT = 300000000

def main():
    print("Lets find the Energy in E=mc^2 \N{SLIGHTLY SMILING FACE}")
    m=int(input("Enter mass in kg: "))
    E = m*SPEED_OF_LIGHT**2
    #print(f"The Energy of E=mc^2 where m = {m} = {E:,}")
    print(E)

main()