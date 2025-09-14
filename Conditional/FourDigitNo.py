# taking input no. and check whether it is four digit number or not
number = int(input("Enter the number : "))

# number must be lies between 999 and 10000
if number > 999 and number < 10000: 
    print(number,"yes number is four digit number ")
else : 
    print(number,"No number is not four  digit number ")