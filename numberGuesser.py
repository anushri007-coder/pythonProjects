#number guessing game
import random

play="y"
best=100

while play:
    play=input("Play?(y/n):")
    if play.lower()=="y":
        a=int(input("Enter starting range:"))
        b=int(input("Enter ending range:"))
        num=random.randint(a,b)
        chance=int(input("Enter number of guesses required:"))
        i=0
        count=0
        flag=False
        while i<chance:
            i=i+1
            guess=int(input("Enter your guess:"))
            if guess < num:
                print("Too low! Try again")
                count=count+1
            elif guess > num:
                print("Too high! Try again")
                count=count+1
            else:
                flag=True
                count=count+1
                print(num, "is correct!")
                print("guessed in",count,"tries")
                break
        if count<best:
            best=count
        print("Best score:",best)
        print('\n')
        if flag == False:
            print(chance, "guesses over!!")
            print("Answer:",num)
    elif play.lower()=="n":
        print("Thanks for playing!!")
        break

    else:
        print("invalid choice!")
        

