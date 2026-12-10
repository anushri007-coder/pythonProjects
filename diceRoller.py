#dice roller
import random

choice="y"
count =0
while choice:
    choice=input("roll dice?(y/n):")
    
    if choice.lower()=="y":
        count=count+1
        n=int(input("Enter number of dice:"))
        l=[]
        i=0
        while i<n:
            val=random.randint(1,6)
            l.append(val)
            i=i+1
        print("numbers rolled:")
        print(l)
        print("dice rolled", count, "times")

    elif choice.lower() == "n":
        print("Thanks for playing!:")
        break

    else:
        print("invalid input!")
