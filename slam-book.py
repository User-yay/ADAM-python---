import sys

def initial_slambook():
    rows = int(input("Please enter initial number of contacts: "))
    cols = 5
    slam_book = []
    
    for i in range(rows):
        print(f"\nEnter contact {i+1} details in the following order (only): ")
        print("Note: * indicates mandatory fields")
        print("....................................................................")
        temp = []
        for j in range(cols):
            if j == 0:
                temp.append(input("Enter name*: ").strip())
                if temp[j] == "":
                    sys.exit("Name is a mandatory field. Process exiting due to blank field...")
            elif j == 1:
                temp.append(input("Enter number*: ").strip())
                if temp[j] == "":
                    sys.exit("Number is a mandatory field. Process exiting due to blank field...")
            elif j == 2:
                temp.append(input("Enter E-mail address: ").strip())
                if temp[j] == "":
                    temp[j] = None
            elif j == 3:
                temp.append(input("Enter date of birth (dd/mm/yy): ").strip())
                if temp[j] == "":
                    temp[j] = None
            elif j == 4:
                temp.append(input("Enter category (family/friend/work/others): ").strip())
                if temp[j] == "":
                    temp[j] = None
        slam_book.append(temp)
        
    print("\nInitial Slambook:", slam_book)
    return slam_book

def add_contact(slam_book):
    dip = []
    for i in range(5):
        if i == 0:
            dip.append(input("Enter name*: ").strip())
            if dip[i] == "":
                sys.exit("Name is a mandatory field. Process exiting due to blank field...")
        elif i == 1:
            dip.append(input("Enter number*: ").strip())
            if dip[i] == "":
                sys.exit("Number is a mandatory field. Process exiting due to blank field...")
        elif i == 2:
            dip.append(input("Enter E-mail address: ").strip())
            if dip[i] == "":
                dip[i] = None
        elif i == 3:
            dip.append(input("Enter date of birth (dd/mm/yy): ").strip())
            if dip[i] == "":
                dip[i] = None
        elif i == 4:
            dip.append(input("Enter category (family/friend/work/others): ").strip())
            if dip[i] == "":
                dip[i] = None
                
    slam_book.append(dip)
    print("Thank you for adding a new contact!")
    return slam_book

def menu():
    print("\n****************************************************************")
    print("1. Add a new contact")
    print("2. Exit")
    return int(input("Please enter your choice: "))

# Main execution
cb = initial_slambook()
ch = 1
while ch == 1:
    ch = menu()
    if ch == 1:
        cb = add_contact(cb)
    else:
        print("Thank you for using the Slambook!")
        break

    