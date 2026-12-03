#Working with binary file 

f = open("binaryfile.bin",'wb') # (wb) for (write binary)
f.write(b"hello binary world yes today is 2/11/2026") 
f.close()

f = open("/Users/shyamalkar/Python_Universe_org/File&Exception_handling/binaryfile.bin", "rb") #rb for (read binary)
data = f.read() 
print(data)
f.close()

