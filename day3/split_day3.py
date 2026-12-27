bill = float(input("Bill amount: "))
friends = int(input("Number of friends: "))
if friends > 0:
    share = bill / friends
    print("Each pays:", round(share, 2))
else:
    print("Friends must be more than 0")
