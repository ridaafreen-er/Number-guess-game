import random
print("This is Number Guessing game!! /n")
num=random.randint(1,100)

for i in range(0,6):
    print("Guess a number between 1 to 100: ")
    guess=int(input("Enter your guess: "))
    
    if guess<num:
        print("Too low!!")
        if (num-guess)<=5:
            print("You are very close!!")
        
    elif guess>num:
        print("Too high!!")
        if (guess-num)<=5:
            print("You are very close!!")
        
    elif guess==num:
        print("You guessed it right!!")
        break
    else: 
        print("Invalid input!!")
else:
    print("Guess over!! The number was ",num)
