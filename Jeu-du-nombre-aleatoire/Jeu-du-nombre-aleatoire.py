import random

essais = 0
score = 7

choix = input("Choisissez votre difficulté\nA: 1-50\nB: 1-100\nC: 1-1000\n")

if choix == "A" or choix == "a":
    random_nombre = random.randint(1, 50)
elif choix == "B" or choix == "b":
    random_nombre = random.randint(1, 100)
elif choix == "C" or choix == "c":
    random_nombre = random.randint(1, 1000)
else:
    print("Choix invalide, on prend le mode normal (1-100)")
    random_nombre = random.randint(1, 100)

nombre = int(input("Devinez le nombre : "))

while True:
    essais += 1

    if nombre == random_nombre:
        print("Vous avez gagné !")
        print(f"Vous avez réussi en {essais} essais")
        print(f"Votre score est : {score}")
        break

    score -= 1

    if essais == 7:
        print("Vous avez perdu !")
        print(f"Le nombre était {random_nombre}")
        break

    if nombre < random_nombre:
        print("Votre nombre est trop petit")
    else:
        print("Votre nombre est trop grand")

    print(f"Essais : {essais} / 7")
    nombre = int(input("Ressayez : "))
