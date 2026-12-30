def number(num):

    if(num>0):
        return("it is povitive number!!!")
    elif(num<0):
        return("it is negative number!!!")
    else:
        return("it is zero!!!")
    
    
a=int(input("enter the non decimal number:"))
print(number(a))