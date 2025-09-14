# Taking input of Marks of English and Math
eng = int(input("enter the marks of english : "))
math = int(input("enter the marks of english : "))

# If both more than 80 -> A grade
if eng > 80 and math > 80 :
    print("Grade :- A")

# If either of marks are more than 80 -> B grade
elif eng > 80 or math > 80 :
    print("Grade :- B")
else : 
    print("Grade :- C")