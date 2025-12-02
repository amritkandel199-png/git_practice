def get_yes_no(prompt: str) ->str:
    while True:
        answer = input(prompt).strip().upper()
        if answer in ("Y","N"):
            return answer
        print("Please enter Y or N. ")
def get_unit() -> str:
    while True:
        unit = input("what's the unit of the temperature you want to convert(C/F)?: ").strip().upper()
        if unit in ("C", "F"):
            return unit
        print("please type C or F.")

def get_temperature(unit: str) -> float:
    while True:
        try:
            temp = float(input(f"Please enter the temperature in {unit}: "))
            return temp
        except ValueError:
            print("Please input numerical value only . ")

def temperature_conversion():
    while True:
        if get_yes_no("Do you want to continue type Y for yes and N for no (Y/N).: ") == "N":
            break

        unit = get_unit()
        temp = get_temperature(unit)

        if unit == "F":
            converted =(temp - 32) * 5/9
            print(f"{temp:.1f}°F is {converted:.1f}°C")
        else:
            converted =(9/5 * temp) +32
            print(f"{temp:.1f}°C is {converted:.1f}°F")

if __name__=="__main__":
    temperature_conversion()


