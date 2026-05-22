import math

# I. calculate payment 
# - 1 request user to 1 object and buying stolen. #
sum = 0
for i in range(1, 4):
    object = input("Enter the name of the object you want to buy: ")
    unit_price = float(input("Enter the unit price of the object: "))
    quantity = int(input("Enter the quantity you want to buy: "))
# - 2. Sum = unit price * quantity.
    sum =  unit_price * quantity
# - 3. apply for logical of sale out.
    if sum >= 1000000: 
        discount = sum * 0.1
        total_payment = sum - discount
    else:
        total_payment = sum
# - 4. print the result.
    input(print("Result: " , total_payment))
# II. Security login system
username = 0
password = 0
while True:
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if username == "admin" and password == "password123":
        print("Login successful!")
        break
    else:
        print("Invalid username or password. Please try again.")
#  Constraint: costumer just only have 3 tiems to login, if over 3 times, print noctify "Your account has been locked" and end the program.
attempts = 0
while attempts < 3:
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if username == "admin" and password == "password123":
        print("Login successful!")
        break
    else:
        attempts += 1
        print("Invalid username or password. Please try again.")        