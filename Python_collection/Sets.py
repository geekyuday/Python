# Creating a Sets
names = {"ram","shyam","mohan","gopal"}
print(names)

# Check length of sets
print(len(names))

# check Data type of sets
print(type(names))

# Accessing items in a sets
for x in names:
    print(x)

# check items present in sets or not
if "ram" in names:
    print("ram is present in sets")

# adding duplicate items = ignored 
names.add ( "ram")
print(names)

# add another sequence in sets 
name_list = ["sri","hari"]
names.update(name_list)
print(names)

# Removing elements from a sets
names.remove("mohan")
print(names)
names.discard("krishna") # no error through if value is not present 

# joining of two sets 
s1 = {'a','b','c','d','e'}
s2 = {'1','2','3','4','5'}
print(s1,s2)
s3 = s2.union(s1)
print(s3)

s1.update(s2)
print(s1)

# Duplicate value only
s1.intersection_update(s2)
print(s1)
