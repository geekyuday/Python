# Mirror operation
input_string = input("Enter the string : ")
n = int(input("Enter number : "))

# Creating dictionary for mirror operation
alphabets = "abcdefghijklmnoprstuvwxyz"
reverse_alphabet = alphabets[::-1]
dict1 = dict(zip(alphabets,reverse_alphabet))

#finding the part of string on which we will do mirror operation
prefix = input_string[0:n-1]
suffix = input_string[n-1:]

#finding the mirror string 
mirror = ""
for i in range(0,len(suffix)):
    mirror = mirror + dict1[suffix[i]]

# Creaating the final result 
res = prefix + mirror
print ("The result is : ",res)
