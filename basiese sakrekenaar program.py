# basiese sakrekenaar program code
# hierdie program doen basiese (+ - * /) berekeninge
# dit gebruik n while loop en n sentinel waarde om te exit

# funksie vir optel
def plus(a, b):
    return a + b

# funksie vir minus
def minus(a, b):
    return a - b

# funksie vir maal
def maal(a, b):
    return a * b

# funksie vir deel
def deel(a, b):
    if b == 0:
        return "Kan nie deur 0 deel nie"
    return a / b

# sentinel waarde
keuse = ""

# while loop hou aan tot "user" exit tik
while keuse != "exit":

    print("Kies 'n operasie: (+ - * /) !")
    print("Tik 'exit om program te sluit.'")

    #kry operasie van 'user' en as dit exit is breauk dit while loop
    keuse = input("operasie: ")

    if keuse == "exit":
        print("Program gesluit.")
        break

    # kry twee nommers en in data tipe float
    num1 = float(input("eerste nommer: "))
    num2 = float(input("tweede nommer: "))

    #roep regte funksie vir elke operasie
    #met if, elif en else vir ongeldige operasie
    if keuse == "+":
        print("Antwoord:", plus(num1, num2))
    elif keuse == "-":
        print("Antwoord:", minus(num1, num2))
    elif keuse == "*":
        print("Antwoord:", maal(num1, num2))
    elif keuse == "/":
        print("Antwoord:", deel(num1, num2))
    else:
        print("Ongeldige Operasie!")