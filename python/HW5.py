#task 1
x = int(input("Enter number:"))
if x < 0:
    print("Enter positive number")
else:
    y = 1
    for i in range(1, x + 1):
        y *= i
    print(f"the factorial of {x} is {y}")
print()

#task 2
for a in range(1, 11):
    for b in range(1,11):
        c = a * b
        print(f"{a} * {b} = {c}")
    print("__________")
    print()

#task 3
price = 50
money = 0
print (f"You have to pay {price} gel.")
while (money < price):
    x = int(input("Insert a bill: "))
    if (x == 5 or x == 10 or x == 20 ):
        money += x
        y = price - money
        if y > 0:
            print(f"You have to pay {y} gel.")
    else:
        print("INVALID BILL. Use only 5,10,20 bills.")
if (money > price):
    print(f"Your change is {money - price} gel.")
else: 
    print(f"You paid full amount.")