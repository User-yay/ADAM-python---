n = int(input("how many characters to preview? "))
file = open("class-notes.txt", 'r')
print(file.read(n))
file.close()
print()

file = open("class-notes.txt", 'r')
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
print()


file = open("class-notes.txt", 'r')
lines = file.readlines()
file.close()
out = open("class-notes.txt", 'w')
for i in range(0, len(lines), 2):
    if not lines[i].startswith(word):
        out.write(lines[i])
out.close()
print("odd Line saved to odd -lines.txt")