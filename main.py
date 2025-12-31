import art
print(art.logo)

bids = {}
more_bidder = True

def find_highest_bidders():
    # winner_name = ""
    # winner_bid = 0
    # for name in bids:
    #     if int(bids[name]) > winner_bid:
    #         winner_name = name
    #         winner_bid = int(bids[name])

    winner_name = max(bids, key=bids.get)
    winner_bid = bids[winner_name]

    print("\n" * 20)
    print(f"The winner is {winner_name} with a bid of ${winner_bid}")

while more_bidder:
    bidder = input("What is your name? ")
    bid = input("How much do you bid? $")
    bids[bidder] = bid

    next_bidder = input("Is there another bidder? Type yes or no ")
    if next_bidder == "no":
        more_bidder = False
        find_highest_bidders()
    else:
        print("\n" * 20)