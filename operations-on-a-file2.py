with open('Codingal.txt', 'w') as file:
    file.write("hi I am penguin i am 1 years old")
file.close

with open('Codingal.txt' ,'r') as file:
    data = file.readlines()
    print("The words in this file are..........")
    for lines in data:
        word = lines.split()
        print(word)
file.close