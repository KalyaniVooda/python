#append

'''f = open("file.txt","a")
f.write("\nincluding pickle will doesnot change data types when loaded")
f.close()

#write
f = open("file.txt","w")
f.write("\nincluding pickle will doesnot change data types when loaded")
f.close()'''

#read
f = open("file.txt","r")
c = f.readlines()
print(c)
f.close()

f = open("file.txt","r")
c = f.read()
print(c)
f.close()'''



