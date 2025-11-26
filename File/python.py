f=open("data.txt", "r")
data=f.read()
print (data)
f.close()

f=open("data.txt", "w")
f.write("Another file")
print(data)
f.close()

f=open("data.txt", "r")
data=f.read()
print (data)
f.close()
