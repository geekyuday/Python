# list 
fruits=["apple","Banana","kiwi"]
print(fruits) #print list
print(type(fruits)) #types of list 
print(len(fruits)) # length of list 
print(fruits[2])
print()

# check if banana is present in fruits
if "Banana" in fruits:
    print("Banana is present in fruits ")
    print()

#Accesssing list
print(fruits[-2])
list2 = [1,2,4,6,7,8,0,98,7,6,56,6,34,4434,53,7,45,798,54,78,353,4,5,5,43,90,3,3,] 
print(list2[5:10])  
print()

# Adding list 
list1 = [42,52,56,5]
print(list1)
list1.append(20)
print(list1)
list1.insert(2,500)
print(list1)
name = ["Uday "]
list1.extend(name)
print(list1)
print()

# Removing items from list
fruits.remove("Banana")
print(fruits)
list1.pop()
print(list1)
print()

# Changing items in a list 
fruits1 = ["Mango","Grapes","Orange","kiwi"]
print(fruits1)
fruits1[0] = "sugarcane"
print(fruits1)
fruits1[1:3] = {"banana"}
print(fruits1)
print()

# Sorting  a List
list3 = [12,23,45,6,45,8,56,5,5,56,]
list3.sort()
print(list3)
list3.sort(reverse=True) # Decending 
print(list3)
fruits1.reverse()
print(fruits1)
print()

#lIst Comprehension
newlist = [i for i in list3 if i>25]
print(newlist)
print()

# Copying a list
new_copy = newlist.copy()
print(new_copy)
print()
new_fruits = fruits + fruits1
print(new_fruits)
print()

# Nested list
