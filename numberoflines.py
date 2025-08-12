myfile=open("text1.txt")
# count=0
# for line in myfile.readlines():
#     count+=1
# print("The number of lines in the file is",count)
linelist=myfile.readlines()
print("The number of lines in the file is :", len(linelist))