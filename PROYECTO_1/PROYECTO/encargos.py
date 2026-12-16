import tkinter as tk
from tkinter import ttk, messagebox
from catalogo import cargar_encargos, guardar_encargos
from registro_libros import cargar_libros, guardar_libro

# Función que se ejecuta al darle al boyón de "Devolver libro" en el menú
def devolver_libro(ventana_nueva):
    sub_ventana = tk.Toplevel(ventana_nueva)
    sub_ventana.title("Devolución de libros")
    sub_ventana.geometry("400x200")
    sub_ventana.config(bg="#F5EBD0")

    encargos = cargar_encargos()
    libros = cargar_libros()

    # Unicamente pide el id del libro a devolver y quién lo tenía
    tk.Label(sub_ventana, text="Introduzca el identificador del libro", bg="#F5EBD0", font=("Arial", 11)).pack()
    id_li_entry = tk.Entry(sub_ventana, font=("Arial", 10))
    id_li_entry.pack()

    tk.Label(sub_ventana, text="Introduzca el nombre del usuario que encargó el libro", bg="#F5EBD0", font=("Arial", 11)).pack()
    usuario_entry = tk.Entry(sub_ventana, font=("Arial", 10))
    usuario_entry.pack()

    # Validación de que los datos sean correctos
    def validacion():
        id_li = id_li_entry.get()
        usuario = usuario_entry.get()

        assert id_li and usuario, messagebox.showerror("Error", "Debe rellenar todos los datos")
        assert id_li.isdigit(), messagebox.showerror("Error", "Debe colocar un id válido")
        id_li = int(id_li)

        # Cuando un libro es devuelto se aumenta la cantidad de este en el catálogo y disminuye en la lista de encargos
        if any(encargo["id"] == id_li and encargo["encargado_por"] == usuario for encargo in encargos):
            for encargo in encargos:
                if encargo["id"] == id_li and encargo["encargado_por"] == usuario:
                    encargo["cantidad"] -= 1
                    if encargo["cantidad"] == 0:
                        encargos.remove(encargo)
                    
            for libro in libros:
                if libro["id"] == id_li:
                    libro["cantidad"] += 1

            # Guardar cambios
            guardar_encargos(encargos)
            guardar_libro(libros)
            messagebox.showinfo("Éxito", "¡Libro devuelto con éxito!")
            sub_ventana.destroy()
        else:
            messagebox.showwarning("No encontrado", "Libro no encontrado, revisa que el id y usuario sean correctos")
            sub_ventana.destroy()
            
    tk.Button(sub_ventana, text="Validar", font=("Arial", 10), command=validacion).pack(pady=10)
    tk.Button(sub_ventana, text="Salir", font=("Arial", 10), command=sub_ventana.destroy).pack()

# Función ejecutada al darle al botón de "Libros encargados" en el menú
# Simplemente muestra una tabla de los encargados ordenados de menor a mayor id
def libros_encargados(ventana_nueva):
    sub_ventana = tk.Toplevel(ventana_nueva)
    sub_ventana.title("Libros encargados")
    sub_ventana.geometry("500x400")
    sub_ventana.config(bg="#F5EBD0")

    encargos = cargar_encargos()
    encargos = sorted(encargos, key= lambda x: x["id"])

    columnas = ("LIBRO ID", "ENCARGADO POR", "ROL", "CANTIDAD")

    tabla = ttk.Treeview(sub_ventana, columns=columnas, show="headings")

    for col in columnas:
        tabla.heading(col, text=col)

    tabla.column("LIBRO ID", width=40, anchor="center")
    tabla.column("ENCARGADO POR", width=120, anchor="center")
    tabla.column("ROL", width=70, anchor="center")
    tabla.column("CANTIDAD", width=50, anchor="e")

    for encargo in encargos:
        tabla.insert("", tk.END, values=(
            encargo["id"],
            encargo["encargado_por"],
            encargo["rol"],
            encargo["cantidad"]
        ))

    tabla.pack(expand=True, fill="both", padx=10, pady=10)
    tk.Button(sub_ventana, text="Salir", command=sub_ventana.destroy).pack(pady=10)

def mostrar_libros_encargados(ventana_nueva, nombre):
    sub_ventana = tk.Toplevel(ventana_nueva)
    sub_ventana.title("Libros encargados")
    sub_ventana.geometry("500x400")
    sub_ventana.config(bg="#F5EBD0")

    encargos = cargar_encargos()
    libros = cargar_libros()

    columnas = ("TITULO", "AUTOR", "CANTIDAD")

    encargos_temporal = []
    encargos_usuarios = []

    tabla = ttk.Treeview(sub_ventana, columns=columnas, show="headings")

    for col in columnas:
        tabla.heading(col, text=col)

    tabla.column("TITULO", width=140, anchor="center")
    tabla.column("AUTOR", width=120, anchor="center")
    tabla.column("CANTIDAD", width=70, anchor="e")
    
    for encargo in encargos: 
        if encargo["encargado_por"] == nombre:
            encargos_temporal.append(encargo)
    for libro in libros:
        for encargo_tem in encargos_temporal:
            if libro["id"] == encargo_tem["id"]:
                encargo_usu = {
                    "titulo": libro["titulo"],
                    "autor": libro["autor"],
                    "cantidad": encargo_tem["cantidad"]
                }
                encargos_usuarios.append(encargo_usu)

    for encargo_perso in encargos_usuarios:
        tabla.insert("", tk.END, values=(
            encargo_perso["titulo"],
            encargo_perso["autor"],
            encargo_perso["cantidad"]
        ))

    tabla.pack(expand=True, fill="both", padx=10, pady=10)
    tk.Button(sub_ventana, text="Salir", command=sub_ventana.destroy).pack(pady=10)

