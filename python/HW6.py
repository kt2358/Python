#task 1
num = [23, 58, 5, 18, 7, 27, 34]
x = 0
y = 0
for i in num:
    x += i
    y += 1
avg = x / y
print(f"The numbers: {num}, The sum of numbers = {x}, The average = {avg} ")
print()

#task 2
x1 = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
x2 = []
for i in x1:
    if i not in x2:
        x2.append(i)
print(f"first list = {x1}, second list = {x2}")
print()

#task 3
import random
y1 = [random.randint(-50, 50) for j in range(20)]
y2 = []
for i in y1:
    if i % 2 == 0:
        y2.append(i)
print(f"first list = {y1}, second list = {y2}")
print()

#task 4
persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33), 
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]
while True:
    name = input("Enter your name (write 'stop' if you want to leave): ")
    if name == "stop":
        break
    correct1 = False
    for human1 in persons:
        if human1[0] == name:
            correct1 = True
            break
    if correct1 == False:
        print("Name is not on list. Try again.")
        continue
    surname = input("Enter your Surname (write 'stop' if you want to leave): ")
    if surname == "stop":
        break
    correct2 = False
    for human2 in persons:
        if human2[1] == surname:
            correct2 = True
            break
    if correct2 == False:
        print("Surname is not on list. Try again.")
        continue
    age = None
    for human3 in persons:
        if human3[0] == name and human3[1] == surname:
            age = human3[2]
            print(f"Your age is {age}.")
            break
