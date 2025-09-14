# taking input number and check divisible by 5 , 3 but not by 15
number = int(input("Enter first number : "))


#checking divisible by 15
if number %15 == 0:
    print(number," is divisible by 15")

else:
    # checking if divisible by 5 and 3
    if number %3 == 0 or number %5 == 0:
        print("Number is not divisible by 15 but divisible by 3 or 5")
    else:
        print("Number is neither divisible by  3 or 5")
