#rock paper scissors
import random




num=int(input("Enter number of players(1/2):"))

if num == 1:
    choice="y"
    while choice:
        i=0
        cwin=0
        uwin=0
        tie=0
        play=input("play?(y/n):")
        if play.lower()=="y":
            print("Best of 3:")
            while i<3:
            
                l=("r",'p','s')
                d={"r":"Rock","s":"Scissors","p":"Paper"}
                cplay=random.choice(l)
                uplay=input("Rock, paper, scissors? (r/p/s):")
                i=i+1
                if uplay not in l:
                    print("Invalid input:")
                    
                print("You chose:",d[uplay])
                print("Computer chose:",d[cplay])

                if uplay==cplay:
                    print("Tie!!\n")
                    tie=tie+1
                elif (uplay=='r' and cplay=='p') or (uplay=='p' and cplay=='s') or (uplay=='s' and cplay=='r'):
                    print("You lose!!\n")
                    cwin=cwin+1
                    if cwin==2:
                        print("Computer won 2/3 games!! Better Luck next time.")
                        break
                else:
                    print("You win\n")
                    uwin=uwin+1
                    if uwin==2:
                        print("Congratulations! You won 2/3 games!!")
                        break

            print("You won:",uwin,"times")
            print("You lost:",cwin,"times")
            print("You tied:",tie,"times")
            print('\n')
        

        if play.lower()=="n":
            print("Thanks for playing!!")
            break

elif num == 2:
    choice="y"

    while choice:
        i=0
        cwin=0
        uwin=0
        tie=0
        play=input("play?(y/n):")
        if play.lower()=="y":
            print("Best of 3:")
            while i<3:
            
            
                d={"r":"Rock","s":"Scissors","p":"Paper"}
                cplay=input("User1-Rock, paper, scissors? (r/p/s):")
                uplay=input("User2-Rock, paper, scissors? (r/p/s):")
                i=i+1
                if uplay not in d.keys():
                    print("Invalid input:")
                    
                print("user1 chose:",d[cplay])
                print("user2 chose:",d[uplay])
                

                if uplay==cplay:
                    print("Tie!!\n")
                    tie=tie+1
                elif (uplay=='r' and cplay=='p') or (uplay=='p' and cplay=='s') or (uplay=='s' and cplay=='r'):
                    print("user1 wins!!\n")
                    cwin=cwin+1
                    if cwin==2:
                        print("user1 won 2/3 games!!")
                        break
                else:
                    print("user2 wins\n")
                    uwin=uwin+1
                    if uwin==2:
                        print("user2 won 2/3 games!!")
                        break

            
            print("user1 won:",cwin,"times")
            print("user2 won:",uwin,"times")
            print("You tied:",tie,"times")
            print('\n')
        

        if play.lower()=="n":
            print("Thanks for playing!!")
            break

else:
    print("Only 1 or 2 players! Please enter again.")
    
