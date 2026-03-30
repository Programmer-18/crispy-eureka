#open the file in read mode and print its contents
file_read = open('Codingal.txt', 'r')
print("file opened in read mode")
print(file_read.read())
file_read.close()

#Open the file in write mode
file_write = open ('Codingal.txt', 'w')
# write in the file
file_write.write("File in write mode.....")
file_write.write("This will overwrite the existing content in the file")
file_write.close()

#Open the file in append mode
file_append = open('Codingal.txt', 'a')
#append
file_append.write("This will be added to the existing content in the file")
file_append.close()

