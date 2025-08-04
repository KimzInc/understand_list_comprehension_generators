import sys

# Memory efficient operations with generators

# Trying with lists first
squares_list = [x**2 for x in range(1000)]

print("Memory size is {} bytes".format(sys.getsizeof(squares_list)))

print("---------------------------------------------------------")

#Trying with generators 

squares_gen = (x**2 for x in range(1000))

print("Memory size is {} bytes".format(sys.getsizeof(squares_gen)))