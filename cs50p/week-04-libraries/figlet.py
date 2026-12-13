import sys
from pyfiglet import Figlet
import random

def main():
    figlet = Figlet()
    availableFonts = figlet.getFonts()

    if(len(sys.argv) == 1):
        fontIdx = random.randint(0,len(availableFonts) -1)
        fontName = availableFonts[fontIdx]
    elif(not sys.argv[1] in ["-font", "--font", "-f"] or not sys.argv[2] in availableFonts):
        exit(-1)
    else:
        fontName = sys.argv[2]

    response = input("Input: ")
    figlet.setFont(font=fontName)
    print(figlet.renderText(response))






main()

