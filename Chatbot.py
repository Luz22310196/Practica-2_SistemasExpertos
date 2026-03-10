import json

try:
    with open("base_conocimiento.json", "r") as archivo:
        conocimiento = json.load(archivo)
except:
    conocimiento = {
        "hola": "Hola, ¿cómo estás?",
        "como estas": "Estoy bien.",
        "de que te gustaria hablar": "Podemos hablar de cualquier tema."
    }

while True:
    pregunta = input("Tu: ").lower()

    if pregunta in conocimiento:
        print("Bot:", conocimiento[pregunta])
    else:
        print("No sé responder eso.")
        nueva = input("¿Cuál debería ser la respuesta?: ")

        conocimiento[pregunta] = nueva

        with open("base_conocimiento.json", "w") as archivo:
            json.dump(conocimiento, archivo, indent=4)

        print("Gracias, aprendí algo nuevo.")
        