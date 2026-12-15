
# ## First attempt which got broken after inputting the dollar and percentage signs

def main():
    dollars = float(input("How much was the meal? "))
    percent = float(input("What percentage would you like to tip? ")) / 100
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

main()

# ## Another attempt where I tried to fix the issue from the first cell

def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    return float(d.removeprefix("$"))


def percent_to_float(p):
    return float(p.removesuffix("%")) / 100

main()



