import sqlite3
from app.config.config import DB_PATH
from app.models.jugador import Jugador

class JugadorRepository:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self.cursor = self.conn.cursor()
        self.cursor.execute("CREATE TABLE IF NOT EXISTS jugadores (uuid TEXT PRIMARY KEY, nombre TEXT, posicion TEXT, edad INTEGER, numero INTEGER, categoria TEXT, habilidades TEXT)")
        self.conn.commit()

    def create_one(self, jugador):
        self.cursor.execute("INSERT INTO jugadores VALUES (?,?,?,?,?,?,?)", (jugador.uuid, jugador.nombre, jugador.posicion, jugador.edad, jugador.numero, jugador.categoria, jugador.habilidades))
        self.conn.commit()

    def find_all(self):
        self.cursor.execute("SELECT * FROM jugadores")
        rows = self.cursor.fetchall()
        return [Jugador(r[0], r[1], r[2], r[3], r[4], r[5], r[6]) for r in rows]

    def find_by_uuid(self, uuid):
        self.cursor.execute("SELECT * FROM jugadores WHERE uuid=?", (uuid,))
        r = self.cursor.fetchone()
        return Jugador(r[0], r[1], r[2], r[3], r[4], r[5], r[6]) if r else None

    def update_one(self, jugador):
        self.cursor.execute("UPDATE jugadores SET nombre=?, posicion=?, edad=?, numero=?, categoria=?, habilidades=? WHERE uuid=?", (jugador.nombre, jugador.posicion, jugador.edad, jugador.numero, jugador.categoria, jugador.habilidades, jugador.uuid))
        self.conn.commit()

    def delete_one(self, uuid):
        self.cursor.execute("DELETE FROM jugadores WHERE uuid=?", (uuid,))
        self.conn.commit()