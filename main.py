def sum(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b
print("\n****************************************\n")
print("1.SUM(+)\n2.SUBTRACT(-)\n3.MULTIPLY(*)\n4.DIVIDE(/)\n")
con="1"
while(1):
    c=int(input("Enter Your Choice :- "))
    if con=="yes":
        n2=float(input("Enter the next Number :- "))
    else:
        n3=float(input("Enter the Number :- "))
        n2=float(input("Enter the next Number :- "))
    n1=n3
    match(c):
        case 1:
            n3=sum(n1,n2)
            print(n3)
        case 2:
            n3=subtract(n1,n2)
            print(n3)
        case 3:
            n3=multiply(n1,n2)
            print(n3)
        case 4:
            n3=divide(n1,n2)
            print(n3)
    con=input("Do you want to continue the Calculation :- ")
    if con=="no":
        exit(0)