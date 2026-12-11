#mode : r -read , w - write, a -append

#read file
# file = open("myfile.txt","r")
# text = file.read() #read entire file
# print(text)
# file.close() 

# file = open("myfile.txt","r")
# text = file.readline() #read specific line 
# print(text)
# file.close() 

# file = open("myfile.txt","r")
# text = file.readlines() #read  entire file in list format
# print(text)
# file.close() 

# #write to a file
# file = open("myfile1.txt","w")
# file.write("namaste!, kaise ho?") #overwrite
# file.close()

# #append mode 
# file = open("myfile1.txt","a")
# file.write("\nagain acha hu.!")  #to avoid the overwrite in write mode for we use append mode
# file.close()                        #incremental add


# close a file
# using with statement 

# with open("myfile.txt") as file:
#     text = file.read()
#     print(text)