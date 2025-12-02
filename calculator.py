#8Simple Calculator- Show menu: +, -, ×, ÷- Ask for two numbers
# Perform operation- Handle division by zero- Loop until user quits
def calculator():
    while True:
        print("1) +")
        print("2) -")
        print("3) *")
        print("4) /")

        op = input("Enter operation(+, -, *, /): ").strip()
        try:
            num1 = float(input("Enter first numer: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("please enter numerical value only")
            continue
        if op =="+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 == 0:
                print("Error:cannot divide by zero.")
                continue
            result = num1 / num2
        else:
            print("Invalid operation.")
            continue

        print(f"Result:{result}")
        again = input("Do you want to calculate again(Y/N): ").strip().upper()
        if again == "N":

            print("That's okay.")
            break

if __name__=="__main__":
    calculator()