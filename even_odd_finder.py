def find(prompt:str) -> str:
    while True:
        play = input(prompt).strip().upper()
        if play in ("Y", "N"):
            return play
        print("please enter Y or N")

def user_input():
    while True:
        if find("Do you want to continue? , Y for yes and N for no(Y/N): ") == "N":
            break

        num = int(input("please enter the number: "))
        if num % 2 == 0:
            print(f"{num} is even number.")
        else:
            print(f"{num} is odd number.")


if __name__=="__main__":
    user_input()
