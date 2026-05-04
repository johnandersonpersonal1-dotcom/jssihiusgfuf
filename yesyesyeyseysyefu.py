


firstfile = input("Enter the name of the first file: ")
secondfile = input("Enter the name of the second file: ")


f1 = open(firstfile, "r")
f2 = open(secondfile, "r")


print("Contents of the first file before appending:", f1.read())
print("Contents of the second file before appending:", f2.read())


f1.close()
f2.close()


f1 = open(firstfile, "a+")
f2 = open(secondfile, "r")

f1.write(f2.read())



f1.seek(0)
f2.seek(0)


print("Contents of the first file after appending:", f1.read())
print("Contents of the second file after appending:", f2.read())


f1.close()
f2.close()