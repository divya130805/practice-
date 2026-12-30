def add(a,b):
    return(a+b)
def div(a,b):
    if(b==0):
        return("zero diviable error")
    else:
        return(a//b)


a=int(input("enter the number 1:"))
b=int(input("enter the number 2:"))
print("the addition of the two number:",add(a,b))
print("the divition of the two number:",div(a,b))