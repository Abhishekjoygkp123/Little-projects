logo = '''
      ___________
      \         /
       )_______(
       |"""""""|_.-._,.---------.,_.-._
       |       | | |               | | ''-.
       |       |_| |_             _| |_..-'
       |_______| '-' `'---------'` '-'
       )"""""""(
      /_________\
      `'-------'`
    .-------------.
   /_______________\
'''
print(logo)

# # My Code
# Bidders_and_bids = {}
# Bids = []
# any_other_bidder = "yes"
# while (any_other_bidder == "yes"):
#     Name = input("What is your name: ")
#     Bid = int(input("What is your bid: $"))
#     Bidders_and_bids[Name] = Bid
#     Bids.append(Bid)
#     any_other_bidder = input("Are there any other bidders? Type 'yes' or 'no'\n")
#     if any_other_bidder == "no":
#         break
#     elif any_other_bidder == "yes":
#         print("\n"*1000)
#         continue
#     else:
#         print("Wrong input. Bids end here.\n")
#         break

# Max_Bid = max(Bids)
# for winner in Bidders_and_bids:
#     if Bidders_and_bids[winner] == Max_Bid:
#         print (f"The winner is {winner} with a bid of ${Max_Bid}")
#         break

#Optimized Code

def find_highest_bidder(bidding_dictionary):
    winner = ""
    highest_bid = 0
    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}")

bids = {}
continue_bidding = True
while continue_bidding:
    name = input("What is your name?: ")
    price = int(input("What is your bid?: $"))
    bids[name] = price
    should_continue = input("Are there any other bidders? Type 'yes' or 'no'\n")
    if should_continue == "no":
        continue_bidding = False
        find_highest_bidder(bids)
    elif should_continue == "yes":
        print("\n"*37)
