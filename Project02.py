from random import randint

r=randint(1,100)
a=-1
guess=1
while (a!=r):
    a=int(input("Guess the number: "))
    if(a>r):
        print("Chosse smaller number")
        guess+=1
    elif(a<r):
        print("Choose greater number")
        guess+=1

print(f"You have choose correct number {r} within {guess} guesses.")
