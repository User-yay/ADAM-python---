import sys

def initial_phonebook():
    rows, cols = int(input("Please enter initial number of contacts: ")), 5


    phone_book = []
    print(phone_book)
    for i in range(rows):
        print("\nEnter contact %d details in the following order (only):" % (i+1))
        print("Note: * indicates mandatory fields")

print("....................................................................")

       temp = []
       for j in range(cols):

         if j == 0:
            temp.append(str(input("Enter name*:")))

            if temp[j] == '' or temp[j] == ' ':
               sys.exit(" name is a mandatory field. process exiting due to  blank feild.......")

         if j  == 1:
                temp.append(int(input("Enter number*: ")))


         if j  == 2:
                temp.append(int(input("Enter E-mail address: ")))

                if temp[j] == '' or temp[j] == ' ':
                 temp[j] = None

         if j  == 3:
                temp.append(int(input("Enter date of birth(dd/mm/yy): ")))

                if temp[j] == '' or temp[j] ==' ':
                  temp = None

         if j  == 4:
                temp.append(int(input("Enter category(famliy/friend/work/others): ")))

                if temp[j] == '' or temp[j] == ' ':
                   temp[j] = None

       phone_book.append(temp)
    print(phone_book)
    return phone_book
def 
