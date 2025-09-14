# match case
number1 = int(input("Enter first number : "))
operator = input("Enter the operator : ")
number2 = int(input("Enter second number : "))

match operator:
    case "+": print("Sum = ",number1+number2)
    case "-": print("Difference = ",number1-number2)
    case "*": print("Product = ",number1*number2)
    case "%": print("remainder = ",number1%number2)
    case "/": print("Quotient = ",number1/number2)
    case _ :
        print("Enter the valid operator")