import tkinter as tk
from tkinter import ttk, messagebox
from app.services.jugador_service import JugadorService

class AppWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestión de Jugadores de Voleibol")
        self.geometry("650x600")
        self.configure(bg="#e8f5e9")
        self.service = JugadorService()
        self.jugadores = []
        self.is_update_jugador = False
        self.jugador_uuid_to_update = None

        tk.Label(self, text="GESTIÓN DE JUGADORES DE VOLEIBOL", font=("Arial", 14, "bold"), bg="#e8f5e9", fg="#1b5e20").grid(row=0, column=0, columnspan=3, pady=15)

        tk.Label(self, text="Nombre:", bg="#e8f5e9", font=("Arial", 11)).grid(row=1, column=0, sticky="e", padx=10, pady=5)
        self.entry_nombre = tk.Entry(self, width=30, font=("Arial", 11))
        self.entry_nombre.grid(row=1, column=1, columnspan=2, padx=10, pady=5, sticky="w")

        tk.Label(self, text="Posición:", bg="#e8f5e9", font=("Arial", 11)).grid(row=2, column=0, sticky="e", padx=10, pady=5)
        self.entry_posicion = ttk.Combobox(self, values=["Armador", "Opuesto", "Central", "Líbero", "Punta"], width=28, font=("Arial", 11), state="readonly")
        self.entry_posicion.grid(row=2, column=1, columnspan=2, padx=10, pady=5, sticky="w")
        self.entry_posicion.set("Seleccionar posición")

        tk.Label(self, text="Edad:", bg="#e8f5e9", font=("Arial", 11)).grid(row=3, column=0, sticky="e", padx=10, pady=5)
        self.entry_edad = tk.Entry(self, width=30, font=("Arial", 11))
        self.entry_edad.grid(row=3, column=1, columnspan=2, padx=10, pady=5, sticky="w")

        tk.Label(self, text="Número:", bg="#e8f5e9", font=("Arial", 11)).grid(row=4, column=0, sticky="e", padx=10, pady=5)
        self.entry_numero = tk.Entry(self, width=30, font=("Arial", 11))
        self.entry_numero.grid(row=4, column=1, columnspan=2, padx=10, pady=5, sticky="w")

        tk.Label(self, text="Categoría:", bg="#e8f5e9", font=("Arial", 11)).grid(row=5, column=0, sticky="e", padx=10, pady=5)
        self.var_categoria = tk.StringVar(value="Juvenil")
        tk.Radiobutton(self, text="Juvenil", variable=self.var_categoria, value="Juvenil", bg="#e8f5e9", font=("Arial", 11)).grid(row=5, column=1, sticky="w")
        tk.Radiobutton(self, text="Adulto", variable=self.var_categoria, value="Adulto", bg="#e8f5e9", font=("Arial", 11)).grid(row=5, column=2, sticky="w")

        tk.Label(self, text="Habilidades:", bg="#e8f5e9", font=("Arial", 11)).grid(row=6, column=0, sticky="e", padx=10, pady=5)
        self.var_saque = tk.BooleanVar()
        self.var_bloqueo = tk.BooleanVar()
        self.var_remate = tk.BooleanVar()
        tk.Checkbutton(self, text="Saque", variable=self.var_saque, bg="#e8f5e9", font=("Arial", 11)).grid(row=6, column=1, sticky="w")
        tk.Checkbutton(self, text="Bloqueo", variable=self.var_bloqueo, bg="#e8f5e9", font=("Arial", 11)).grid(row=7, column=1, sticky="w")
        tk.Checkbutton(self, text="Remate", variable=self.var_remate, bg="#e8f5e9", font=("Arial", 11)).grid(row=8, column=1, sticky="w")

        tk.Label(self, text="Jugadores Registrados:", bg="#e8f5e9", font=("Arial", 11, "bold")).grid(row=9, column=0, columnspan=3, pady=(15,5))
        self.lista = tk.Listbox(self, width=70, height=8, font=("Arial", 10))
        self.lista.grid(row=10, column=0, columnspan=3, padx=15, pady=5)

        self.insert_btn = tk.Button(self, text="Insertar jugador", bg="#2e7d32", fg="white", font=("Arial", 11, "bold"), width=15, command=self.insert_jugador)
        self.insert_btn.grid(row=11, column=0, pady=15)
        tk.Button(self, text="Actualizar", bg="#1565c0", fg="white", font=("Arial", 11, "bold"), width=15, command=self.update_jugador).grid(row=11, column=1, pady=15)
        tk.Button(self, text="Eliminar", bg="#c62828", fg="white", font=("Arial", 11, "bold"), width=15, command=self.delete_jugador).grid(row=11, column=2, pady=15)

        self.render_data_table()

    def clear_entries(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_posicion.set("Seleccionar posición")
        self.entry_edad.delete(0, tk.END)
        self.entry_numero.delete(0, tk.END)
        self.var_categoria.set("Juvenil")
        self.var_saque.set(False)
        self.var_bloqueo.set(False)
        self.var_remate.set(False)

    def get_habilidades(self):
        h = []
        if self.var_saque.get(): h.append("Saque")
        if self.var_bloqueo.get(): h.append("Bloqueo")
        if self.var_remate.get(): h.append("Remate")
        return ", ".join(h)

    def insert_jugador(self):
        nombre = self.entry_nombre.get()
        posicion = self.entry_posicion.get()
        edad = self.entry_edad.get()
        numero = self.entry_numero.get()
        if nombre == "" or posicion == "Seleccionar posición" or edad == "" or numero == "":
            messagebox.showwarning("Advertencia", "Debe completar todos los campos")
            return
        try:
            edad_int = int(edad)
            numero_int = int(numero)
        except:
            messagebox.showwarning("Advertencia", "Edad y Número deben ser números")
            return
        if self.is_update_jugador:
            self.service.update_one(self.jugador_uuid_to_update, nombre, posicion, edad_int, numero_int, self.var_categoria.get(), self.get_habilidades())
            messagebox.showinfo("Éxito", "Jugador actualizado correctamente")
            self.is_update_jugador = False
            self.insert_btn.config(text="Insertar jugador")
        else:
            self.service.create_one(nombre, posicion, edad_int, numero_int, self.var_categoria.get(), self.get_habilidades())
            messagebox.showinfo("Éxito", "Jugador registrado correctamente")
        self.render_data_table()
        self.clear_entries()

    def update_jugador(self):
        try:
            idx = self.lista.curselection()[0]
            jugador = self.jugadores[idx]
            self.is_update_jugador = True
            self.jugador_uuid_to_update = jugador.uuid
            self.entry_nombre.delete(0, tk.END)
            self.entry_nombre.insert(0, jugador.nombre)
            self.entry_posicion.set(jugador.posicion)
            self.entry_edad.delete(0, tk.END)
            self.entry_edad.insert(0, jugador.edad)
            self.entry_numero.delete(0, tk.END)
            self.entry_numero.insert(0, jugador.numero)
            self.var_categoria.set(jugador.categoria)
            self.insert_btn.config(text="Actualizar jugador")
        except:
            messagebox.showinfo(title="Información", message="No hay jugador para actualizar!")

    def render_data_table(self):
        self.lista.delete(0, tk.END)
        self.jugadores = self.service.find_all()
        for j in self.jugadores:
            self.lista.insert(tk.END, str(j))

    def delete_jugador(self):
        try:
            idx = self.lista.curselection()[0]
            jugador = self.jugadores[idx]
            if messagebox.askyesno("Confirmar", "¿Desea eliminar este jugador?"):
                self.service.delete_one(jugador.uuid)
                self.render_data_table()
                messagebox.showinfo("Éxito", "Jugador eliminado correctamente")
        except:
            messagebox.showinfo(title="Información", message="No hay jugador para eliminar!")