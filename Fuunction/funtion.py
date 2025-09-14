#write a funtion that print hello world

def printhello():
    print("hello world !!")


printhello()

def add(n1 , n2):
    sum = n1 + n2
    return sum

x = 8
y = 6
#positional argument
print("The sum is : ",add(x,y))

#keyword argument (named arguments)
#print("the sum is ",add(n2=3 , n1=8))

#Default argument


#Arbitrary argument
def addAllNumber(*arguments):
    sum = 0
    for i in arguments:
        sum += i
    return sum
output = addAllNumber(2,5,7,8,52,9,5,5,3,8,8,7)
print("The sum is : ",output)


#Keyworded Arguments
def studentInfo(**kwarg):
    for x,y in kwarg.items():
        print(x," is ",y)

studentInfo(name = "Uday",age =20,city = "Purnea")
studentInfo(name = "XXXX",age =19,city = "xxxxxx")