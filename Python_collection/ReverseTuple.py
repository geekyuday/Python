# Reverse in Touple
print()
input_tuple = (1,2,3,4,5,6,7,8)
print(type(input_tuple))


# Adding reverse value in a list
list = []
for x in reversed(input_tuple):
    list.append(x)
print(type(list))
output_tuple = tuple(list)
print(output_tuple)
print(type(output_tuple))
print() 