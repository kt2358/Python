#task 1
my_dict = {i: i ** 2 for i in range(1, 11)}
print(my_dict)
print()

#task2
products = [
    {"cola": {
        "price": 1.5,
        "quantity": 10
    }},
    {"fanta": {
        "price": 2.5,
        "quantity": 5
    }},
    {"snickers": {
        "price": 3.5,
        "quantity": 12
    }},
    {"water": {
        "price": 4.5,
        "quantity": 8
    }},
    {"beer": {
        "price": 6.5,
        "quantity": 5
    }}
]
#a
for i in products:
    for name in i:
        print(name)
#b
sum = 0
for i in products:
    for price in i.values():
        sum += price["price"] * price["quantity"]
print(f"ToTal cost: {sum}")
print()

#task 3
fruits = {}
while True:
    x = input("Enter your favorite fruit: ")
    if x == "stop":
        break
    if x in fruits:
        fruits[x] += 1
    else:
        fruits[x] = 1
print(fruits)
print()