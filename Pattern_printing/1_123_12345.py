n = int(input("Enter the row number : "))

for i in range(1,n+1):
    #printing spaces5

    print(" " * (n-i),end="")

    #printing digit
    for j in range(1,2*i):
        print(j,end="")
    print()