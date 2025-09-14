# taking input number and check whether it is greatest among three number
a = int(input("Enter first number : "))
b = int(input("Enter second number : "))
c = int(input("Enter third number : "))

#checking greatest among three number
if a > b:
   if a > c :
      print(a,"is greatest number")
   else :
      print(c,"is greatest number")
elif b > c:
    print(b,"is greatest number")
else:
    print(c,"is greatest number")
