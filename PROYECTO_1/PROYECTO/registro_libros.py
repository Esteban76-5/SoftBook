import tkinter as tk
from tkinter import messagebox, ttk
import json

# Función para cargar la lista de diccionarios de libros.json
def cargar_libros():
    try:
        with open("libros.json", "r", encoding="utf-8") as archivo:
            libros = json.load(archivo)
    except FileNotFoundError:
        libros = []
    return libros

# Función para guardar la lista de diccionarios en un archivo json
def guardar_libro(libros):
    with open("libros.json", "w", encoding="utf-8") as archivo:
        json.dump(libros, archivo, indent=4, ensure_ascii=False)

# Ventana que aparece después de presionar el botón de registrar libro en el menú
def inicio_registro_libro(ventana_nueva):
    sub_ventana = tk.Toplevel(ventana_nueva)
    sub_ventana.title("Registro de libros")
    sub_ventana.geometry("400x300")
    sub_ventana.config(bg="#F5EBD0")

    generos = [
        "Fantasía", "Ciencia ficción", "Romance", "Terror", "Realismo Mágico",
        "Misterio", "Historia", "Aventura", "Poesía", "Educativo", "Infantil"
    ]

    libros = cargar_libros()

    # Datos especificos del libro
    tk.Label(sub_ventana, text="Introduzca el nombre del libro", bg="#F5EBD0", font=("Arial", 11)).pack()
    titulo_libro_entry = tk.Entry(sub_ventana, font=("Arial", 10))
    titulo_libro_entry.pack(pady=10)

    tk.Label(sub_ventana, text="Introduzca el autor del libro", bg="#F5EBD0", font=("Arial", 11)).pack()
    autor_libro_entry = tk.Entry(sub_ventana, font=("Arial", 10))
    autor_libro_entry.pack(pady=10)

    tk.Label(sub_ventana, text="Introduzca el año de publicación del libro", bg="#F5EBD0", font=("Arial", 11)).pack()
    año_libro_entry = tk.Entry(sub_ventana, font=("Arial", 10))
    año_libro_entry.pack(pady=10)

    genero1 = ttk.Combobox(sub_ventana, values=generos, state="readonly", font=("Arial", 10)) 
    genero1.set("Seleccione un género")                                                           
    genero1.pack()

    def registrar_libro():
        titulo = titulo_libro_entry.get().strip().capitalize()
        autor = autor_libro_entry.get().strip().capitalize()
        año = año_libro_entry.get().strip()
        genero = genero1.get()
        id_li = len(libros) + 1

        for libro in libros:
            if id_li == libro["id"]:
                id_li += 1

        # Validaciones
        if not titulo or not autor or not año:
            messagebox.showerror("Error", "Recuerde rellenar todos los datos")
            sub_ventana.destroy()
            return
        if not año.isdigit():
            messagebox.showerror("Error", "Recuerde poner el formato correcto del año")
            sub_ventana.destroy()
            return
        if not len(año) == 4:
            messagebox.showerror("Error", "Recuerde poner el formato correcto del año")
            sub_ventana.destroy()
            return
        if genero == "Seleccione un género":
            messagebox.showerror("Error", "Recuerde seleccionar un género")
            sub_ventana.destroy()
            return
        # Aquí se accede a cada diccionario dentro de los libros, y en caso de ya existir, simplemente se suma la cantidad que hay
        for libro in libros:
            if libro["titulo"] == titulo and libro["autor"] == autor and libro["año"] == año:
                libro["cantidad"] += 1
                guardar_libro(libros)
                messagebox.showinfo("Éxito", "Libro registrado con éxito")
                return
        # En caso de no existir, se agrega con .append a la lista
        libros.append({"id": id_li, "titulo": titulo, "autor": autor, "año": año, "genero": genero, "cantidad": 1})
        guardar_libro(libros)
        messagebox.showinfo("Éxito", "Libro registrado con éxito")

    tk.Button(sub_ventana, text="Registrar libro", font=("Arial", 10), command=registrar_libro).pack(pady=10)
    tk.Button(sub_ventana, text="Salir", font=("Arial", 10), command=sub_ventana.destroy).pack()
    