
x = int(input("Enter Right Triangle's first Cathetus:"))
y = int(input("Enter Right Triangle's second Cathetus:"))
z = (x ** 2 + y ** 2) ** 0.5
print(f"Hypotenuse = {z}")
s = (x * y) / 2
print(f"triangle's area = {s}")

print()
seconds = int(input("Enter Seconds:"))
hours = seconds // 3600
seconds1 = seconds % 3600
minutes = seconds1 // 60
seconds2 = seconds1 % 60

print(f"{hours} hour, {minutes} minute, {seconds2} second")

