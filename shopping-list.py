file_name = "shopping-list.txt"

shopping_file = open(file_name, "w")

shopping_file.write("shopping list\n")
shopping_file.write("1. milk\n")
shopping_file.write("2. bread\n")
shopping_file.close()

shopping_file = open(file_name, "r")
content = shopping_file.read()
shopping_file.close()