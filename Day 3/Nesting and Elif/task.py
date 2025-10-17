print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age?"))
    if age >= 18:
        print("The entry fee is $12.00!")
    elif age <= 10:
        print("The entry fee is $5.00!")
    else:
        print("The entry fee is $7.00!")
else:
    print("Sorry you have to grow taller before you can ride.")
