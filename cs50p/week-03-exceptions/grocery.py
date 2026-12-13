def main():
    groceryList = getList()
    printList(groceryList)

def getList():
    list_count = {}
    try:
        while True:
            item = input("").strip()
            if not item:
                continue
            if (not item.upper() in list_count):
                 list_count[item.upper()] = 1
            else:
                 list_count[item.upper()] += 1
    except EOFError:
        return list_count

def printList(listcount):
    for itm in sorted(listcount):
        print(f"{listcount[itm]} {itm}")

main() 