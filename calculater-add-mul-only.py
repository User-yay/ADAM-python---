print("reoweoueoirupoiuwr")

print("C A L C U L A T O R")

a = int(input("Put number one: "))
b = int(input("Put number two: "))

def multiply():
    print("Answer:", a * b)

def add():
    print("Answer:", a + b)

choice = int(input("1 for multiply, 2 for add: "))

if choice == 1:
    multiply()
elif choice == 2:
    add()
else:
    print("Invalid choice!")

