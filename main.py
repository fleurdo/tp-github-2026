from fonctions import celsius_vers_fahrenheit, fahrenheit_vers_celsius


def lancer_convertisseur():
    print("=== Convertisseur de température ===")
    print("1. Celsius -> Fahrenheit")
    print("2. Fahrenheit -> Celsius")
    choix = input("Choisissez une option (1 ou 2) : ").strip()

    if choix == "1":
        valeur = float(input("Entrez la température en °C : "))
        resultat = celsius_vers_fahrenheit(valeur)
        print(f"{valeur} °C = {resultat:.2f} °F")
    elif choix == "2":
        valeur = float(input("Entrez la température en °F : "))
        resultat = fahrenheit_vers_celsius(valeur)
        print(f"{valeur} °F = {resultat:.2f} °C")
    else:
        print("Choix invalide.")


if __name__ == "__main__":
    lancer_convertisseur()
