class personajeMCU:
    def __init__(self, nombre, superheroe, genero):
        self.nombre = nombre
        self.superheroe = superheroe
        self.genero = genero

def resolver_marvel(cola):
    cola_aux = []

    nombre_capitana_marvel = ""
    femeninos = []
    masculinos = []
    superheroe_scott_lang = ""
    comienza_con_s = []
    encontrada_carol = False
    heroina_carol = ""

    while len(cola) > 0:
        p = cola.pop(0)

        if p.superheroe == "Capitana Marvel":
            nombre_capitana_marvel = p.nombre

        if p.genero == "F":
            femeninos.append(p.superheroe)

        if p.genero == "M":
            masculinos.append(p.nombre)

        if p.nombre == "Scott Lang":
            superheroe_scott_lang = p.superheroe

        if p.nombre.startswith('S') or p.superheroe.startswith('S'):
            comienza_con_s.append(f"{p.nombre} ({p.superheroe}), Genero: {p.genero}")
        
        if p.nombre == "Carol Danvers":
            encontrada_carol = True
            heroina_carol = p.superheroe

        cola_aux.append(p)

    while len(cola_aux) > 0:
        cola.append(cola_aux.pop(0))

    print(f"a- Nombre de capitana marvel: {nombre_capitana_marvel}")
    print(f"b- Superheroes femeninos: {femeninos}")
    print(f"c- Personajes masculinos: {masculinos}")
    print(f"d- Superheroes de Scott Lang: {superheroe_scott_lang}")
    print(f"e- Nombres con S: {comienza_con_s}")
    print(f"f- Carol Danvers {'esta' if encontrada_carol else 'no esta'}, heroina: {heroina_carol}")

cola1 = [
    personajeMCU("Tony Stark", "Iron Man", "M"),
    personajeMCU("Steve Rogers", "Capitan America", "M"),
    personajeMCU("Natasha Romanoff", "Black Widow", "F"),
    personajeMCU("Carol Danvers","Capitana Marvel","F"),
    personajeMCU("Scott Lang","Ant-Man","M"),
    personajeMCU("Sam Wilson","Falcon","M")
]

resolver_marvel(cola1)