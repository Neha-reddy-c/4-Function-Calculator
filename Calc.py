def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def mul(n1, n2):
    return n1 * n2

def div(n1, n2):
    return n1 / n2

ops = {
    "+" : add,
    "-" : sub,
    "*" : mul,
    "/" : div,
}

cal = True

while cal == True:
    print(r"""
 _____________________
|  _________________  |
| |   CALCULATOR    | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | * | |
| |___|___|___| |___| |
| | 0 | . | = | | / | |
| |___|___|___| |___| |
|_____________________|
""")
    n1 = float(input("What is your first number? "))
    print("+")
    print("-")
    print("*")
    print("/")
    con = "Y"
    while con == "Y":
        op = input("What operation would you like to perform? ")
        n2 = float(input("What is your second number? "))
        ans = (ops[op](n1, n2))
        print(ans)
        n1 = float(ans)
        con = input("Would you like to continue with the same number? Y or N ").upper()