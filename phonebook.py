import sys

def initial_phonebook():
    rows, cols = int(input("Please enter initial number of contacts: ")), 5
    phone_book = []
    
    for i in range(rows):
        print(f"\nEnter contact {i+1} details in the following order (only):")
        print("Note: * indicates mandatory fields")
        print("....................................................................")
        
        temp = []
        for j in range(cols):
            if j == 0:
                temp.append(input("Enter name*: ").strip())
                if temp[j] == '':
                    sys.exit("Name is a mandatory field. Process exiting due to blank field...")

            elif j == 1:
                # Stored as string to preserve leading zeros or formatting
                temp.append(input("Enter number*: ").strip())
                if temp[j] == '':
                    sys.exit("Number is a mandatory field. Process exiting due to blank field...")

            elif j == 2:
                temp.append(input("Enter E-mail address: ").strip())
                if temp[j] == '':
                    temp[j] = None

            elif j == 3:
                temp.append(input("Enter date of birth (dd/mm/yy): ").strip())
                if temp[j] == '':
                    temp[j] = None  # Fixed: changed from temp = None

            elif j == 4:
                temp.append(input("Enter category (family/friend/work/others): ").strip())
                if temp[j] == '':
                    temp[j] = None

        phone_book.append(temp)
        
    print("\nInitial Phonebook:", phone_book)
    return phone_book

def menu():
    print("\n--- Phonebook Menu ---")
    print("1. Add new contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4. Update contact")
    print("5. Display all contacts")
    print("6. Exit")

    choice = int(input("Enter your choice: "))
    return choice

def add_contact(phone_book):
    dip = []
    for i in range(len(phone_book)):
        if i == 0:
            dip.append(str(input("Enter name*: ")))
            
        if i == 1:
            dip.append(str(input("Enter number*: ")))
            
        if i == 2:
            dip.append(str(input("Enter E-mail address: ")))
                       
        if i == 3:
            dip.append(str(input("Enter date of birth (dd/mm/yy): ")))
            
        if i == 4:
            dip.append(str(input("Enter category (family/friend/work/others): ")))

    phone_book.append(dip)

    return phone_book
def remove_existing(phone_book):
    query = (str(input("Enter the name of person you want to remove :")))

    temp = 0

    for i in range(len(phone_book)):
        if query == phone_book[i][0]:
            temp += 1 

            print(phone_book.pop(i))
            print("you have removed the person you wished to remove. they can no longer conatct you.")

            return phone_book
    if temp == 0:
        print("The person you are trying to remove is not in your contact list. Please check the spelling and try again/ Error 454.")
        return phone_book
def delete_contact(phone_book):
    return phone_book.clear()


def search_contact(phone_book):
    choice = int(input("Search by:\n1. Name\n2. Number\n3. E-mail address\n4. Date of birth\n5. Category\nEnter your choice: "))
    temp = []
    check = -1

    if choice == 1:
        query = str(input("Enter name to search: "))
        for i in range(len(phone_book)):
            if query == phone_book[i][0]:
                temp.append(phone_book[i])
                check = i
    elif choice == 2:
        query = str(input("Enter number to search: "))
        for i in range(len(phone_book)):
            if query == phone_book[i][1]:
                temp.append(phone_book[i])
                check = i
    elif choice == 3:
        query = str(input("Enter E-mail address to search: "))
        for i in range(len(phone_book)):
            if query == phone_book[i][2]:
                temp.append(phone_book[i])
                check = i
    elif choice == 4:
        query = str(input("Enter date of birth to search: "))
        for i in range(len(phone_book)):
            if query == phone_book[i][3]:
                temp.append(phone_book[i])
                check = i
    elif choice == 5:
        query = str(input("Enter category to search: "))
        for i in range(len(phone_book)):
            if query == phone_book[i][4]:
                temp.append(phone_book[i])
                check = i
    else:
        print("invalid choice. try again ")
        return  -1
    if check == -1:
        return -1
    else: 
    display_all(temp)
    return check

def display_all(phone_book):
    if not phone_book:
        print("Phonebook is empty.")
    else:
        for i in range(len(phone_book)):
            print(phone_book[i])
def thanks():
    print("\nThank you for using the phonebook application. Goodbye!")
    sys.exit(thnk yu nw leaing ap) 
    # Main function code

print("....................................................................")

print("Hello dear user, welcome to our smartphone directory system")

print("You may now proceed to explore this directory")

print("....................................................................")

# This is solely meant for decoration purpose only.

# You're free to modify your interface as per your will to make it look interactive

ch = 1
pb = initial_phonebook()
while ch in (1, 2, 3, 4, 5):
 ch = menu()
 if ch == 1:
  pb = add_contact(pb)
 elif ch == 2:
  pb = remove_existing(pb)
 elif ch == 3:
  pb = delete_all(pb)
 elif ch == 4:
  d = search_existing(pb)
 if d == -1:
  print("The contact does not exist. Please try again")
 elif ch == 5:
  display_all(pb)
 else:
  thanks()













































































































































































































































































































