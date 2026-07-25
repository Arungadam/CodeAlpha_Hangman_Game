'''Build a terminal/console-based game where a secret word is randomly chosen, and the user guesses it letter by letter until they either complete the word or run out of attempts.'''
import random

words=["cat","dog","egg","banana","arun"]
secret=random.choice(words)
wrong=0
guesses=""

print("~~~~~Welcome To HangMan Game~~~~~\n")
print("Let's Start The Game :--->\n")

while wrong<6:
    
    display=""
    for letter in secret:
        if letter in guesses:
            display += letter + " "
            print("Correct Guess Guru..\n")
        else:
            display += "_ "
    print("The Word is :",display)

    if "_" not in display:
        print("You won the Game!!!!!")
        print("Hurreeee.....\n")
        break

    guess=input("Enter a Letter : ").lower()
    guesses +=guess

    if guess not in secret:
        wrong += 1
        print(f"Wrong Guess only {6-wrong} Chances\n")

if wrong==6:
    print("Game Over!!!!  The Secret Word is :",secret)
    print("Thank You!..........\n")

if wrong == 0:
    print("You got :⭐⭐⭐")

elif wrong==1 or wrong==3:
    print("You Got :⭐⭐")
    
else:
    print("You Got :⭐")
