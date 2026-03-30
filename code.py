print("simple calculator app")
num_1= float(input("enter the 1st number:"))
num_2= float(input("enter the 2nd number:"))
sum=num_1 + num_2
sub=num_1 - num_2
multiple=num_1 * num_2
div = num_1 / num_2
while True:
    opr=str (input("give the operation +,-,*,/,all"))
    if opr == "+" :
        print (sum)
        break
    elif opr=="-":
     print (sub)
    elif opr=="*":
        print (multiple)
    elif opr=="/":
        print (div)
    elif opr=="all":
        print (sum)
        print (sub)
        print (multiple)
        print (div)
        break
    else:
        print ("please give only operations")
