messages_emotions = {
    "content": "Je déborde d'énergie .",
    "triste": "Ce n'est pas grave de ne pas aller bien.",
    "en colere": "Respire un instant.",
    "fatigue": "Ton corps a besoin de repos.",
    "stresse": "Prends une grande inspiration."
}

print("Bienvenue dans Traducteur-Émotions !")
print("Comment te sens-tu aujourd'hui ?")

emotion = input("Entre une émotion : ").strip().lower()

if emotion in messages_emotions:
    print(messages_emotions[emotion])

else:
    emotions_disponibles = ", ".join(messages_emotions.keys())

    print("Je ne connais pas encore cette émotion.")
    print(f"Tu peux essayer avec : {emotions_disponibles}.")