
print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
total = (bill + ((tip/100) * 100)) / people
print(f"Each person should just shut up and pay: ${round(total, 2)}!")


"""
pre_tip_total = 100
tip = 100.00 * (10/100)
num_people = 2
total = (pre_tip_total + tip) / 2
print(round(total, 2))
"""