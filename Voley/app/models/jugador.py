class Jugador:
    def __init__(self, uuid, nombre, posicion, edad, numero, categoria, habilidades):
        self.uuid = uuid
        self.nombre = nombre
        self.posicion = posicion
        self.edad = edad
        self.numero = numero
        self.categoria = categoria
        self.habilidades = habilidades

    def __str__(self):
        return f"{self.nombre} | {self.posicion} | {self.edad} años | #{self.numero} | {self.categoria} | {self.habilidades}"