#first task
weight = float(input("Enter your weight(kg):"))
height = float(input("Enter your height(m):"))
if weight > 0 and height > 0:
 bmi = weight / (height ** 2)
 if bmi < 19:
  print("you're underweight")
 elif bmi <= 25:
  print("you're normalweight")
 else:
  print("you're overweight")
else:
 print("Use positive numbers.")
print()

#second task
x = float(input("Enter number1:"))
operator = input("Enter operator:")
y = float(input("Enter number2:"))
if operator == "+":
 print(x + y)
elif operator == "-":
 print(x - y)
elif operator == "*":
 print(x * y)
elif operator == "/":
 try:
  print(x / y)
 except ZeroDivisionError:
  print("Error")
else:
 print("Error")
print()

#third task
a = float(input("Enter first number:"))
b = float(input("Enter second number:"))
c = float(input("Enter third number:"))
if a == b or a == c or b == c:
 print("Enter different numbers.")
else:
 if a > b and a > c:
  d = a
 elif b > a and b > c:
  d = b
 else:
  d = c
print(f"The biggest number is: {d}")

