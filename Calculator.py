
def main():
    print("Välkommen till miniräknaren!")
    print("Här kan du räkna med två tal.")

    while True:
        tal1 = float(input("Ange första talet: "))
        tal2 = float(input("Ange andra talet: "))

        print("\nVälj räknesätt:")
        print("1. Addition (+)")
        print("2. Subtraktion (-)")
        print("3. Multiplikation (*)")
        print("4. Division (/)")

        raknesatt = input("Välj alternativ (1-4): ")

        if raknesatt == "1":
            resultat = tal1 + tal2

        elif raknesatt == "2":
            resultat = tal1 - tal2

        elif raknesatt == "3":
            resultat = tal1 * tal2

        elif raknesatt == "4":
            resultat = tal1 / tal2

        else:
            print("Ogiltigt val!")
            continue

        print("Resultatet är:", resultat)

        fortsatt = input("\nVill du göra en ny beräkning? (ja/nej): ")

        if fortsatt.lower() == "nej":
            print("Tack för att du använde miniräknaren!")
            break

        elif fortsatt.lower() == "ja":
            continue

        else:
            print("Ogiltigt val. Programmet avslutas.")
            break


main()
