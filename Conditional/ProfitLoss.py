# Decision making ie:- If_else Statement
# Take input and check whether Profit or Loss 

cost_price = int(input("Enter the cost price : "))
sell_price = int(input("Enter the selling price : "))

if cost_price == sell_price:
    print("NO Profit NO Loss !!")
elif cost_price >sell_price :
    print("Losss !! ",cost_price-sell_price)
else:
    print("Profit !! ",sell_price-cost_price)
