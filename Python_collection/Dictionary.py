phones = {
    "Uday" : 9304,
    "krishna" : 8452,
    "Mohan" : 7545
    
}
#Printing Dictionary
print(phones)
# Checking types of Dictionary
print(type(phones))

# Accessing items
print(phones.get("krishna"))
print(phones["Uday"])

# length of dictionary
print(len(phones))

#print value of key
print(phones.keys())

#update value in dict
phones["Uday"] = 827165
print(phones["Uday"])

# Add elements in dict
phones["kia"] = 46513
print(phones)

more_phones = {
    "kia" : 55455
}
phones.update(more_phones)
print(phones)


# Removing elements 
phones.pop("kia")
print(phones)

phones.popitem() # This will remove last addad items
print(phones)
print()

# empty the dictionary
# phones.clear()
# print(phones)

# printing values of a dictionary
for x in phones: # only value printing
    print(phones[x]) 
print()

for x,y in phones.items(): # key and value
    print(x,y)

print()
# Nested dictionary
phones2 = {
    "Area1" : {
        "a" : 5,
        "b" : 10,
        "c" : 20
    },
    "Area2" : {
        "d" : 40,
        "e" : 80,
        "f" : 160
    }
}
print(phones2["Area1"]["c"])
print(phones2["Area2"]["f"])