#    print the marks, percentage and grade of a student

while True:
    sno = (input("Enter the number of student : "))
    if int(sno) not in range(100,201):
        print(f"The number {sno} is invalid")
    else:
        break


print("-"*40)

#    code for validation of name

while True:
    res = True
    sname = (input("Enter the name of the student : "))
    if sname.isdigit():
        print("Don't enter numbers as name ")
    elif sname.isspace():
        print("Don't enter space as name ")
    elif len(sname)==0:
        print("You must enter your name ")
    else:
        words=sname.split()
        for i in words:
            if not i.isalpha():
                res = False
                break
        if res:
            sname=" ".join(words)
            break
        print(f"{sname} is invalid name try again")


print("-"*40)

#   code for c language marks

while True:
    cm = (input("Enter the marks of c language :"))
    if cm.isdigit():
        if int(cm)<=0 or int(cm)>100:
            print("The marks must be between 1 and 100")
        else:
            break
    else:
        print("Invalid marks try again")

print("-"*40)

#   code for c++ marks

while True:
    cppm = (input("Enter the marks of c language :"))
    if cppm.isdigit():
        if int(cppm)<=0 or int(cppm)>100:
            print("The marks must be between 1 and 100")
        else:
            break
    else:
        print("Invalid marks try again")


print("-"*40)

#   code for python marks

while True:
    pym = (input("Enter the marks of c language :"))
    if pym.isdigit():
        if int(pym)<=0 or int(pym)>100:
            print("The marks must be between 1 and 100")
        else:
            break
    else:
        print("Invalid marks try again")

#  code for percentage, grade and report card

print("*"*50)

print("\t\tReport Card")

print("*"*50)

print(f"\tThe NO of Student is : {sno}")

print(f"\tThe Name of Student is : {sname.capitalize()}")

totmarks=int(cm)+int(cppm)+int(pym)
print(f"\tThe Total marks of Student is: {totmarks}")

percentage= (totmarks/300)*100
print(f"\tThe Percentage of Student is: {percentage}")

if int(cm)<40 or int(cppm)<40 or int(pym)<40:
    print("\tThe Grade of Student is : Fail")
elif totmarks in range(250,301):
    print("\tThe Grade of Student is : Distinctive")
elif totmarks in range(200,250):
    print("\tThe Grade of Student is : First")
elif totmarks in range(150,200):
    print("\tThe Grade of Student is : Second")
elif totmarks in range(120,150):
    print("\tThe Grade of Student is : Third")

print("*"*50)





