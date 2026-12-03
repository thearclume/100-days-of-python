#todo 1 ask the user input
name = input("What is your name?")
bid_amount = int(input("What is your bid amount?"))

bid_record = {}

#todo 2 save data into dictionary
bid_record[name] = bid_amount

#todo 3 wheather if new user want to bid or not
while True:
    new_user = input("Is there a new user who wants to bid? (yes/no): ")
    if new_user == "yes":
        name = input("What is your name?")
        bid_amount = int(input("What is your bid amount?"))
        bid_record[name] = bid_amount
    else:
        break

#todo 4 compare the bid amount and find the highest bidder
def find_highest_bidder(bid_record):
    bid_amount = 0
    winner = ""
    for bidder in bid_record:
        if bid_amount < bid_record[bidder]:
            bid_amount = bid_record[bidder]
            winner = bidder

    print(f"The winner is {winner} with a bid of ${bid_amount}")