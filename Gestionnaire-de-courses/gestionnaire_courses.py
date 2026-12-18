courses = []

print("=== GESTIONNAIRE DE COURSES ===")

choix = ""
while choix != "4":

    print()
    print("--- MENU ---")
    print("1. ajouter")
    print("2. supprimer")
    print("3. afficher")
    print("4. quitter")

    choix = input("Ton choix : ")

    if choix == "1":
        article = input("Que veux-tu ajouter ? ")
        if article in courses:
            print("Déjà dans la liste !")
        else:
            courses.append(article)
            print(article, "ajouté")

        print()
        print("Ta liste :")
        numero = 1
        for article in courses:
            print(numero, "-", article)
            numero = numero + 1

    elif choix == "2":
        if len(courses) == 0:
            print("La liste est vide, rien à supprimer")
        else:
            numero = 1
            for article in courses:
                print(numero, "-", article)
                numero = numero + 1
            numero_suppr = input("Numéro à supprimer : ")
            if numero_suppr.isdigit():
                position = int(numero_suppr)
                if position >= 1 and position <= len(courses):
                    enleve = courses.pop(position - 1)
                    print(enleve, "supprimé")
                else:
                    print("Ce numéro n'existe pas")
            else:
                print("Tu dois taper un numéro")

    elif choix == "3":
        if len(courses) == 0:
            print("La liste est vide")
        else:
            print()
            print("Ta liste de courses :")
            numero = 1
            for article in courses:
                print(numero, "-", article)
                numero = numero + 1

    elif choix == "4":
        print("Bye !")

    else:
        print("Je n'ai pas compris, tape 1, 2, 3 ou 4")

print("Ta liste finale :")
if len(courses) == 0:
    print("(vide)")
else:
    numero = 1
    for article in courses:
        print(numero, "-", article)
        numero = numero + 1
