import random5
a=random.randint(1,100)

guess=int(input("enter the numbeer:"))
if(a==guess):
    print("wow!! you guessed the number")
else:
    print("you lossed")
print("the machine guessed number is:",a)