
aanmeldingen = set()
playlist = []
status = {}


def menu():
    print("\n--- Schoolfeest ---")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg nummer toe aan playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")


def registreer_aanmeldingen():
    namen = input("Voer namen in, gescheiden door komma's: ")

    for naam in namen.split(","):
        naam = naam.strip()

        if naam == "":
            continue

        if naam in aanmeldingen:
            print(naam, "is al aangemeld.")
        else:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(naam, "is aangemeld.")


def bekijk_aanmeldingen():
    print("\n--- Aanmeldingen ---")

    if len(aanmeldingen) == 0:
        print("Er zijn nog geen aanmeldingen.")
    else:
        for naam in sorted(aanmeldingen):
            print(naam)


def voeg_nummer_toe():
    titel = input("Titel van het nummer: ")
    artiest = input("Naam van de artiest: ")

    playlist.append((artiest, titel))

    print("Nummer toegevoegd aan de playlist.")


def bekijk_playlist():
    print("\n--- Playlist ---")

    if len(playlist) == 0:
        print("De playlist is leeg.")
    else:
        for artiest, titel in playlist:
            print(artiest, "-", titel)


def verwerk_betaling():
    naam = input("Voor welke persoon is er betaald? ").strip()

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (True, aanwezig)

        print("Betaling verwerkt voor", naam)
    else:
        print("Deze persoon is niet aangemeld.")


def verwerk_aanwezigheid():
    naam = input("Welke persoon is aangekomen? ").strip()

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (betaald, True)

        print(naam, "is nu aanwezig.")
    else:
        print("Deze persoon is niet aangemeld.")


def bekijk_status():
    naam = input("Van welke persoon wil je de status zien? ").strip()

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]

        print("\n--- Status van", naam, "---")
        print("Aangemeld: Ja")

        if betaald:
            print("Betaald: Ja")
        else:
            print("Betaald: Nee")

        if aanwezig:
            print("Aanwezig: Ja")
        else:
            print("Aanwezig: Nee")
    else:
        print("Aangemeld: Nee")


def einde_programma():
    print("Einde programma!")


while True:
    menu()

    keuze = input("Kies een optie: ")

    match keuze:
        case "1":
            registreer_aanmeldingen()

        case "2":
            bekijk_aanmeldingen()

        case "3":
            voeg_nummer_toe()

        case "4":
            bekijk_playlist()

        case "5":
            verwerk_betaling()

        case "6":
            verwerk_aanwezigheid()

        case "7":
            bekijk_status()

        case "8":
            einde_programma()
            break

        case _:
            print("Ongeldige keuze. Probeer opnieuw.")
