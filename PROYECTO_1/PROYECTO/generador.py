# generar_libros.py
import random
from faker import Faker
import tkinter as tk
from tkinter import messagebox
from registro_libros import cargar_libros, guardar_libro
from catalogo import cargar_encargos, guardar_encargos

fake = Faker('es_CO')

def generar_libros(cantidad):
    libros = cargar_libros()
    generos = [
        "Fantasía", "Ciencia ficción", "Romance", "Terror", "Realismo Mágico",
        "Misterio", "Historia", "Aventura", "Poesía", "Educativo", "Infantil"
    ]

    for _ in range(1, cantidad + 1):
        id_li = len(libros) + 1
        for libro in libros:
            if id_li == libro["id"]:
                id_li += 1
        libro = {
            "id": id_li,
            "titulo": fake.catch_phrase(),
            "autor": fake.name(),
            "año": random.randint(1950, 2025),
            "cantidad": random.randint(1, 20),
            "genero": random.choice(generos)
        }
        libros.append(libro)

    guardar_libro(libros)

    messagebox.showinfo("Generador de Libros", f"✅ Se generaron {cantidad} libros en 'libros.json'.")

def generar_usuarios(sub_ventana, cantidad):
    from usuario import guardar_usuario, cargar_usuario

    usuarios = cargar_usuario()
    encargos = cargar_encargos()
    libros = cargar_libros()

    caracteres = "abcdefghijklmnñopqrstuvwxyzABCDEFGHIJKLMNÑOPQRSTUVWXYZ0123456789!@#$%^&*()-_=+;:,.<>/?"
    

    for i in range(1, cantidad + 1):
        id_usu = len(usuarios) + 1
        for usuario in usuarios:
            if id_usu == usuario["id"]:
                id_usu += 1
        usuario = {
            "id": id_usu,
            "nombre": fake.name(),
            "contrasena": "".join(random.choice(caracteres) for _ in range(10)),
            "rol": "Cliente"
            
        }
        
        usuarios.append(usuario)
    
    usuario_azar = [usuario_fake["nombre"] for usuario_fake in usuarios if usuario_fake["rol"] == "Cliente"]
    cantidad_general = sum(libro["cantidad"] for libro in libros)
    libros_cantidad = cantidad * 2

    if libros_cantidad > cantidad_general:
        messagebox.showwarning("Error", "Hay muy pocos libros para realizar este faker")
        sub_ventana.destroy()
        return

    ids = [libro["id"] for libro in libros if libro["cantidad"] != 0]

    for _ in range(libros_cantidad):
        libros_escogidos = random.choice(ids)
        nombre = random.choice(usuario_azar)

        for libro in libros:
            if libros_escogidos == libro["id"]:
                libro["cantidad"] -= 1
                if libro["cantidad"] == 0:
                    ids.remove(libro["id"])
                for encargo in encargos:
                    if encargo["id"] == libro["id"] and encargo["encargado_por"] == nombre:
                        encargo["cantidad"] += 1
                        guardar_libro(libros)
                        guardar_encargos(encargos)
                        guardar_usuario(usuarios)
                        messagebox.showinfo("Generador de Libros", f"✅ Se generaron {cantidad} usuarios")
                        return
                for i in usuarios:
                    if nombre == i["nombre"]:
                        rol = i["rol"]
                        encargos.append({"id": libro["id"], "encargado_por": nombre, "rol": rol, "cantidad": 1})

    messagebox.showinfo("Generador de Libros", f"✅ Se generaron {cantidad} usuarios")
    guardar_libro(libros)
    guardar_encargos(encargos)
    guardar_usuario(usuarios)
    
# Ventana generadora de libros
def ventana_generador_libro():
    sub_ventana = tk.Toplevel()
    sub_ventana.title("Generar Libros Aleatorios (Colombia)")
    sub_ventana.geometry("350x150")
    sub_ventana.config(bg="#F5EBD0")
    sub_ventana.resizable(False, False)

    tk.Label(sub_ventana, text="📚 Cantidad de libros a generar:", bg="#F5EBD0", font=("Arial", 11)).pack(pady=10)

    entry_cantidad = tk.Entry(sub_ventana, font=("Arial", 10))
    entry_cantidad.pack(pady=5)

    def crear():
        try:
            cantidad = int(entry_cantidad.get())
            if cantidad <= 0:
                raise ValueError
            generar_libros(cantidad)
            sub_ventana.destroy()
        except ValueError:
            messagebox.showerror("Error", "Por favor ingresa un número válido mayor que 0.")
            sub_ventana.destroy()


    tk.Button(sub_ventana, text="Generar", command=crear, font=("Arial", 10)).pack(pady=10)

def ventana_generador_usuarios():

    sub_ventana = tk.Toplevel()
    sub_ventana.title("Generar Usuarios Aleatorios")
    sub_ventana.geometry("350x150")
    sub_ventana.config(bg="#F5EBD0")
    sub_ventana.resizable(False, False)

    tk.Label(sub_ventana, text="Cantidad de usuarios a generar:", bg="#F5EBD0", font=("Arial", 11)).pack(pady=10)

    entry_cantidad = tk.Entry(sub_ventana, font=("Arial", 11))
    entry_cantidad.pack()

    def crear():
        try:
            cantidad = int(entry_cantidad.get())
            if cantidad <= 0:
                raise ValueError
            generar_usuarios(sub_ventana, cantidad)
            sub_ventana.destroy()
        except ValueError:
            messagebox.showerror("Error", "Por favor ingresa un número válido mayor que 0.")

    tk.Button(sub_ventana, text="Generar", command=crear, font=("Arial", 10)).pack(pady=10)

