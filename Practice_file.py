#make number guessing game
#Generate random number 1–100-Ask user for a guess-If guess > number → “Too high”-If guess < number →
# “Too low”-Count attempts-When correct → print attempts-Ask: “Play again? (Y/N)”-Repeat or exit
from random import randint


def generate_number(start=0, end=100):
    return randint(start, end)

def play_game():
    secret = generate_number()
    attempt = 0
    while True:
        try:
            answer = int(input("please enter your guess.: "))
        except ValueError:
            print("please enter numerical value between 0-100.")
            continue
        attempt += 1
        if secret > answer:
            print("Too low , try again")
        elif secret < answer:
            print("Too high ,try again")
        else:
            print(f"correct! on {attempt} attempt")
            break
def main():
    while True:
        play_game()
        more = input("Do you want to play some more(Y/N).:").strip().upper()
        if more == "N":
            print("Thanks for playing")
            break
if __name__=="__main__":
    main()



