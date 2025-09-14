# Creating a touple
colour = ("red","yellow","green")

# Creating a touple with 1 item
fruits = ("Apple",) # touple
print(type(fruits))

fruit = tuple(("Banana"))

# Check length of tuple
print(len(fruits))

# Accessing items in tuple
print(colour[0])
print(colour[1])
print(colour[-1]) # Negative indexing
print(colour[-2])
print(colour[1:3]) # Range Indexing
print(colour[-2:]) # Negative Range Indexing

# Check if items present in tuple
if "green" in colour:
    print("Green is pesent in tuple")

# traversing in touple
for i in colour:
    print(i)

# Concatenation in tuple
more_colour = ("Pink","brown","white")
colour = colour + more_colour
print(colour)

# Unpacking Colour
colour1, colour2, colour3 = more_colour
print(colour1,colour2,colour3)
