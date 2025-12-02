#make number guessing game
#Generate random number 1–100-Ask user for a guess-If guess > number → “Too high”-If guess < number →
# “Too low”-Count attempts-When correct → print attempts-Ask: “Play again? (Y/N)”-Repeat or exit
from random import randint


def number_generator(start=0, end=100):
    return randint(start, end)

def game_play():
    secret = number_generator()
    attempt = 0
    while True:
        try:
            play1 = int(input("please enter the first guess.: "))
        except ValueError:
            print("please enter numerical value only")
            continue
        attempt += 1
        if secret > play1:
            print("Too low, guess higher")
        elif secret < play1:
            print("Too high, guess lower")
        else:
            print(f"you have guessed {secret} correct on {attempt} attempt")
            break

def main():
    while True:
        game_play()
        again = input("Do you want to play again (Y/N).: ").strip().upper()
        if again =="N":
            print("Play again sometime.")
            break
if __name__=="__main__":
    main()

