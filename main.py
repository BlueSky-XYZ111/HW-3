def myfunction1(n):
    if(n>0):
        return
    for i in range(0,n+1):
        print("codingal")

    myfunction1(n/2)
    myfunction1(n/3)

print("Recurrence relation of first function: T(n)= T(n/2) + T(n/3) + n")

def myfunction2(n):
    if(n <=1 ):
        return
    print("Codingal")
    myfunction2(n-1)

print("Recurrence relation of second function: T(n)= T(n-1)+ n")
