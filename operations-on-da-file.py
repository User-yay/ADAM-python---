file_read = open('Codingal.txt', 'r')
print("File in Read mode -")
print(file_read.read())
file_read.close()

file_write = open('codingal.txt', 'w')
file_write.write(" file in write mode...... ")
file_write.write(" hi i am pegin. i eat fsh. me to young to spell. i am 6 melenials lod")
file_write.close 


file_append = open('codingal.txt' , 'a')
file_append.write("\n File in append mode ......")
file_append.write("see you later humangator")
file_append.close


