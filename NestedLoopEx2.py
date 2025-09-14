#   program to print prime numbers randomly entered

n = int(input("Enter how many numbers you want to get :"))
if n<=0:
    print("Invalid Input")
else:
    lst = []
    for i in range(1,n+1):
        val = int(input("Enter the numbers :"))
        lst.append(val)
    else:
        print(lst)
        res = True
        for num in lst:
            for j in range(2,num):
                if num%j == 0:
                    res = False
            if res:
                print(f"{num} is Prime")
