file = open('Codingal.txt', 'r')
Counter = 0


content = file.read()
colist = content.split('\n')

for i in colist:
    if i :
        Counter += 1
print("This is the number of lines in this file")
print(Counter)



# file = open('Codingal.txt', 'a')
# file.write(' this is one of the best ways to learn python programming language')
# file.write(' i am a yummy yummy pizzzzza')
# file.close()
    