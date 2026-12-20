a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

def add():
    total = a + b
    print(total)

def multiply():
    total = a * b
    print(total)

choice = input("Multiply or add? ").lower()

if choice == "add":
    add()
elif choice == "multiply":
    multiply()
else:
    print("Error")
