def main():
    amount_due = 50
    amount_paid = 0
    while amount_due > 0:
        print(f"Amount Due: {amount_due}")
        insert_coin = int(input("Insert Coin: "))
        if(insert_coin == 25 or insert_coin == 10 or insert_coin ==5):
            amount_paid += insert_coin
            amount_due -= insert_coin
        if(amount_due <= 0):
            change_due = amount_paid - 50
            print(f"Change Owed: {change_due}")
main()