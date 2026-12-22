from fonctions import (
    celsius_vers_fahrenheit,
    fahrenheit_vers_celsius,
    celsius_vers_kelvin,
)


def lancer_convertisseur():
    print("=== Convertisseur de température ===")
    print("1. Celsius -> Fahrenheit")
    print("2. Fahrenheit -> Celsius")
    print("3. Celsius -> Kelvin")
    choix = input("Choisissez une option (1, 2 ou 3) : ").strip()

    try:
        if choix == "1":
            valeur = float(input("Entrez la température en °C : "))
            resultat = celsius_vers_fahrenheit(valeur)
            print(f"{valeur} °C = {resultat:.2f} °F")
        elif choix == "2":
            valeur = float(input("Entrez la température en °F : "))
            resultat = fahrenheit_vers_celsius(valeur)
            print(f"{valeur} °F = {resultat:.2f} °C")
        elif choix == "3":
            valeur = float(input("Entrez la température en °C : "))
            resultat = celsius_vers_kelvin(valeur)
            print(f"{valeur} °C = {resultat:.2f} K")
        else:
            print("Choix invalide.")
    except ValueError:
        print("Erreur : veuillez entrer un nombre valide.")


if __name__ == "__main__":
    lancer_convertisseur()
