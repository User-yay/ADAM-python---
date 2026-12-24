user = input("Enter a number to see if it is Disarium (5 digits only): ")

a = int(user[0])
b = int(user[1])
c = int(user[2])
d = int(user[3])
e = int(user[4])


class Check:
    def __init__(self):
        if a + b**2 + c**3 + d**4 + e**5 == int(user):
            print("It is a Disarium number")
        else:
            print("It is not a Disarium number")

print("do you want to check")
Check()