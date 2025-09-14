#   program to print mul table of random numbers

n = int(input("Enter number you want to print the table : "))
if n<=0:
    print("Invalid Input")
else:
    lst = []
    for i in range(1,n+1):
        val = int(input("Enter elements of list :"))
        lst.append(val)
    else:
        print(lst)
        for num in lst:
            if num <= 0:
                pass
            else:
                print("-"*40)
                for table in range(1,11):
                    print(f"{num} x {table} = {num*table}")



