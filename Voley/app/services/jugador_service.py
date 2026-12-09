import uuid
from app.models.jugador import Jugador
from app.repositories.jugador_repository import JugadorRepository

class JugadorService:
    def __init__(self):
        self.repository = JugadorRepository()

    def create_one(self, nombre, posicion, edad, numero, categoria, habilidades):
        jugador = Jugador(str(uuid.uuid4())[:8], nombre, posicion, edad, numero, categoria, habilidades)
        self.repository.create_one(jugador)

    def find_all(self):
        return self.repository.find_all()

    def find_by_uuid(self, uuid):
        return self.repository.find_by_uuid(uuid)

    def update_one(self, uuid, nombre, posicion, edad, numero, categoria, habilidades):
        jugador = Jugador(uuid, nombre, posicion, edad, numero, categoria, habilidades)
        self.repository.update_one(jugador)

    def delete_one(self, uuid):
        self.repository.delete_one(uuid)