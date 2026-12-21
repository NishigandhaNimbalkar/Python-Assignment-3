from sys import getsizeof

Var1=input("Enter Value...")

#datatype
Dtype=type(Var1)
print("Data Type Of variable= ",Dtype)

#Memory Address
MAddress=id(Var1)
print("Memory Address Of variable= ",MAddress)

#return memory size(in byte)
ByteMemorySize=getsizeof(Var1)
print("Memory Size Of variable in Byte= ",ByteMemorySize)