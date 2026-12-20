import os 
print("checking if my_file exists or not...... ")
if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
else:
    print("the file does not exist")

file = open('Shoping-list', 'w')
file.write("hello my name is 00Adadadadadadadad15")
file.close

file = open('Shoping-list', 'a')
file.write("hello my name is 00Adadadadadadadad15")
file.close

file = open("Shoping list", 'r')
lines = file.readlines()
file.close()

print("The number of lines in the file is:", len(lines))
for i in range(len(lines)):
    print("Line", i + 1, ":", lines[i].strip())
print()

word = input("Enter a word to search in the file: ")
file = open("class-notes.txt", 'r')
for line in file:
    if line.startswith(word):
        print("skip ->", line.strip())
    else:
        print("keep ->", line.strip())
file.close()
