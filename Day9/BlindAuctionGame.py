from art import logo
print(logo)
# TODO-1: Ask the user for input
bid_details = {}
ad_details = True
while ad_details==True :
        name = input("What is your name?\n")
        bid_value = float(input("What is your bid?\n"))
        bid_details[name] = bid_value
        more_name = input("Would you like to see more details? (y/n)\n")
        if more_name == "n" :
            ad_details = False

print(bid_details)
values = []
for name in bid_details:
    values.append(bid_details[name])

max_bid = max(values)
print(max_bid)
winner = ""
for name in bid_details:
    if bid_details[name] == max_bid :
        winner = name

print("Winner is: ", winner)


