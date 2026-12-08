import sys

from phonebook import add_contact

def initial_phonebook():
    rows, cols = int(input("Please enter initial number of contacts: ")), 5
    slam_book = []
    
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

        slam_book.append(temp)
        
    print("\nInitial Slambook:", slam_book)
    return slam_book

def menu():
    print("****************************************************************")
    dip = []
    for i in range(len(slam_book)):
     if i == 0:
                      dip.append(input("Enter name*: ").strip())
                      if dip[i] == '':
                          sys.exit("Name is a mandatory field. Process exiting due to blank field...")
      
     elif i == 1:
                      dip.append(input("Enter number*: ").strip())
                      if dip[i] == '':
                          sys.exit("Number is a mandatory field. Process exiting due to blank field...")
      
     elif i == 2:
                      dip.append(input("Enter E-mail address: ").strip())
                      if dip[i] == '':
                          dip[i] = None
      
     elif i == 3:
                      dip.append(input("Enter date of birth (dd/mm/yy): ").strip())
                      if dip[i] == '':
                          dip[i] = None  # Fixed: changed from temp = None
      
     elif i == 4:
                      dip.append(input("Enter category (family/friend/work/others): ").strip())
                      if dip[i] == '':
                          dip[i] = None
    slam_book.append(dip)
    print("Thank you for adding a new contact!")
    ch = 1
    Cb = initial_slambook()
    while ch in (1, 2, 3, 4, 5):
       ch = menu()
       if ch == 4:
             cb = add_contact(Cb)
       else:
             thanks