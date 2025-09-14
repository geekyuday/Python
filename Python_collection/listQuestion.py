# Swapping of elements of list 
# indices are given 
# Ex :- [23,65,19,90] idx1 = 0, idx2 = 2
# output : [19,65,23,90]

n = int(input("Enter the size of list : "))
list = []
for _ in range(n):
    num = int(input())
    list.append(num)

idx1 = int(input("Enter first index "))
idx2 = int(input("Enter Second index "))
print(list)

# Sswapping of elements of given index
temp = list[idx1]
list[idx1] = list[idx2]
list[idx2] = temp

print(list)