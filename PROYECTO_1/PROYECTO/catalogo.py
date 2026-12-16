import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import json
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from registro_libros import cargar_libros, guardar_libro



# Función para cargar la lista de diccionarios de encargos.json
def cargar_encargos():
    try:
        with open("encargos.json", "r", encoding="utf-8") as archivo:
            encargos = json.load(archivo)
    except FileNotFoundError:
        encargos = []

    return encargos

# Función para guardar la lista de diccionarios de encargos en un archivo json
def guardar_encargos(encargos):
    with open("encargos.json", "w", encoding="utf-8") as archivo:
        json.dump(encargos, archivo, indent=4, ensure_ascii=False)

# Función que se ejecuta después de darle al botón catálogo en el menú principal
def inicio_catalogo(ventana_nueva):
    sub_ventana = tk.Toplevel(ventana_nueva)
    sub_ventana.title("Catálogo de libros")
    sub_ventana.geometry("900x600")
    sub_ventana.config(bg="#F5EBD0")
    
    libros = cargar_libros()

    columnas = ("ID", "TITULO", "AUTOR", "GÉNERO", "AÑO", "CANTIDAD")

    # Esto crea una tabla
    tabla = ttk.Treeview(sub_ventana, columns=columnas, show="headings") # La subventana es donde aparecerá, las columnas es su "identificador interno"
                                                                         # es como una especie de variable para llamarlas
                                                                         # el show es para que se vea como tabla, sino se vería como mapa conceptual/árbol
    # Agrega el texto de los encabezados
    for col in columnas:
        tabla.heading(col, text=col)
    # Modifica cada columna, en tamaño y posición
    tabla.column("ID", width=40, anchor="center")
    tabla.column("TITULO", width=180, anchor="center")
    tabla.column("AUTOR", width=180, anchor="center")
    tabla.column("GÉNERO", width=120, anchor="center")
    tabla.column("AÑO", width=60, anchor="center")
    tabla.column("CANTIDAD", width=50, anchor="e")

    # Inserta los datos de los libros en cada columna
    for libro in libros:
        tabla.insert("", tk.END, values=( #El "" vacio es un parametro que se llena cuando es un "mapa conceptual", así que aquí lo ponemos vacio porque es una tabla
            libro["id"],
            libro["titulo"],
            libro["autor"],
            libro["genero"],
            libro["año"],
            libro["cantidad"]
        ))
    tabla.pack(expand=True, fill="both", padx=10, pady=10) # Pa que se pueda expandir y crecer en acho y alto

    # Sub función para encargar un libro
    def encargar_libro():
        encargos = cargar_encargos()
        seleccion = tabla.selection()
        assert seleccion, messagebox.showwarning("Error", "Debe seleccionar el libro que quiere encargar")
        
        # Se accede a los datos de la columna 
        items = tabla.item(seleccion[0]) # El indice 0 es porque la seleccion devuelve una tupla estilo ("I001", ) ya que algunas tablas permiten escoger más de una fila
        if items["values"][5] == 0:
            messagebox.showwarning("Lote de libro vacio", "No contamos con este libro de momento, pronto lo volveremos a tener")
            sub_ventana.destroy()
            return

        sub_sub_ventana = tk.Toplevel(sub_ventana)
        sub_sub_ventana.title("Proceso de encargo")
        sub_sub_ventana.geometry("450x150")
        sub_sub_ventana.config(bg="#F5EBD0")

        tk.Label(sub_sub_ventana, text="Ingrese el usuario de la persona que va a encargar", bg="#F5EBD0", font=("Arial", 11)).pack(pady=10)
        nombre_entry = tk.Entry(sub_sub_ventana, font=("Arial", 10))
        nombre_entry.pack()

        def procesar():
            from usuario import cargar_usuario
            usuarios = cargar_usuario()
            nombre = nombre_entry.get()

            for usuario in usuarios:
                if nombre == usuario["nombre"]:
                    if usuario["rol"] == "Administrador":
                        messagebox.showwarning("Error", "Los administradores no pueden encargar libros")
                        sub_ventana.destroy()
                        sub_sub_ventana.destroy()
                        return

            if not nombre in [usuario["nombre"] for usuario in usuarios]:
                messagebox.showwarning("Error", "Usuario no encontrado, recuerde que debe estar registrado")
                sub_ventana.destroy()
                sub_sub_ventana.destroy()
                return
            
            # el items["values"] contiene cada valor en una lista de esa fila en el orden que los pusimos, por eso los indices después de la clave
            # Cuando se encarga un libro, la cantidad disponible de este se disminuye y la cantidad de este aumenta en los encargos
            # donde solo se guarda el id, quién lo encargó y cuantos encargó
            for libro in libros:
                if items["values"][0] == libro["id"]:
                    libro["cantidad"] -= 1
                    for encargo in encargos:
                        if encargo["id"] == libro["id"] and encargo["encargado_por"] == nombre:
                            encargo["cantidad"] += 1
                            guardar_libro(libros)
                            guardar_encargos(encargos)
                            messagebox.showinfo("Encargo", f"Se realizó el encargo del libro: {items['values'][1]}")
                            sub_sub_ventana.destroy()
                            sub_ventana.destroy()
                            return
                    for usuario in usuarios:
                        if usuario["nombre"] == nombre:
                            encargos.append({"id": libro["id"], "encargado_por": nombre, "rol": usuario["rol"], "cantidad": 1,})
            
            # Guardamos los cambios
            guardar_libro(libros)
            guardar_encargos(encargos)
            messagebox.showinfo("Encargo", f"Se realizó el encargo del libro: {items['values'][1]}")

            sub_sub_ventana.destroy()
            sub_ventana.destroy()
            
            
        tk.Button(sub_sub_ventana, text="Procesar encargo", font=("Arial", 10), command=procesar).pack(pady=10)
    
    def eliminar_libro():
        seleccion = tabla.selection()
        items = tabla.item(seleccion[0])

        for libro in libros:
            if items["values"][0] == libro["id"]:
                libros.remove(libro)
                guardar_libro(libros)
        messagebox.showinfo("Éxito", "¡Libro eliminado con éxito!")
        sub_ventana.destroy()

    tk.Button(sub_ventana, text="Encargar libro", font=("Arial", 10), command=encargar_libro).pack()
    tk.Button(sub_ventana, text="Eliminar libro", font=("Arial", 10), command=eliminar_libro).pack(pady=10)

    tk.Button(sub_ventana, text="Salir", font=("Arial", 10), command=sub_ventana.destroy).pack()

# Función que muestra una gráfica del catálogo
def mostrar_grafica_catalogo():

    libros = cargar_libros()

    assert libros, messagebox.showerror("Error", "No hay libros en el catálogo")
    ids = [str(libro["id"]) for libro in libros]
    cantidades = [libro["cantidad"] for libro in libros]

    plt.figure(figsize=(7,4))
    plt.bar(ids, cantidades, color="#2196F3")
    plt.title("Catálogo de libros")
    plt.xlabel("Id de libros")
    plt.ylabel("Cantidad")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Función que muestra una gráfica de los encargos
def mostrar_grafica_encargos():
    encargos = cargar_encargos()
    datos = {}
    
    for encargo in encargos:
        if encargo["encargado_por"] not in datos:
            datos[encargo["encargado_por"]] = 0
        datos[encargo["encargado_por"]] += encargo["cantidad"]

    nombres = list(datos.keys())
    cantidades = list(datos.values())

    plt.figure(figsize=(7,4))
    plt.bar(nombres, cantidades, color="#2196F3")
    plt.title("Libros encargados por usuario")
    plt.xlabel("Usuario")
    plt.ylabel("Cantidad de libros")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def mostrar_grafica_genero():

    libros = cargar_libros()
    datos = {}
    
    for libro in libros:
        if libro["genero"] not in datos:
            datos[libro["genero"]] = 0

        datos[libro["genero"]] += libro["cantidad"]
    generos = list(datos.keys())
    cantidades = list(datos.values())

    plt.figure(figsize=(7,4))
    plt.bar(generos, cantidades, color="#2196F3")
    plt.title("Generos de libro dentro de catálogo")
    plt.xlabel("Géneros")
    plt.ylabel("Cantidad de libros")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def tabla_usuarios(ventana_nueva):
    from usuario import cargar_usuario, guardar_usuario

    usuarios = cargar_usuario()

    sub_ventana = tk.Toplevel(ventana_nueva)
    sub_ventana.title("Tabla de usuarios")
    sub_ventana.geometry("500x400")
    sub_ventana.config(bg="#F5EBD0")

    columnas = ("ID", "NOMBRE", "ROL")

    tabla = ttk.Treeview(sub_ventana, columns=columnas, show="headings")

    for col in columnas:
        tabla.heading(col, text=col)
    tabla.column("ID", width=30, anchor="w")
    tabla.column("NOMBRE", width=80, anchor="w")
    tabla.column("ROL", width=50, anchor="w")
    

    for usuario in usuarios:
        tabla.insert("", tk.END, values=(
            usuario["id"],
            usuario["nombre"],
            usuario["rol"]
        ))
    tabla.pack(expand=True, fill="both", padx=10, pady=10)

    def eliminar_usuario():
        seleccion = tabla.selection()
        assert seleccion, messagebox.showwarning("Error", "Debe seleccionar el usuario que quiere eliminar")
        
        # Se accede a los datos de la columna 
        items = tabla.item(seleccion[0]) 
        
        for usuario in usuarios:
            if items["values"][0] == usuario["id"]:
                usuarios.remove(usuario)
                  
        messagebox.showinfo("Éxito", "Usuario eliminado con éxito")
        guardar_usuario(usuarios)
        sub_ventana.destroy()

    tk.Button(sub_ventana, text="Eliminar usuario", font=("Arial", 10), command=eliminar_usuario).pack(pady=10)
    tk.Button(sub_ventana, text="Salir", font=("Arial", 10), command=sub_ventana.destroy).pack()

def inicio_catalogo_usuario(ventana_nueva):
    sub_ventana = tk.Toplevel(ventana_nueva)
    sub_ventana.title("Catálogo de libros")
    sub_ventana.geometry("900x600")
    sub_ventana.config(bg="#F5EBD0")
    
    libros = cargar_libros()

    columnas = ("ID", "TITULO", "AUTOR", "GÉNERO", "AÑO", "CANTIDAD")

    # Esto crea una tabla
    tabla = ttk.Treeview(sub_ventana, columns=columnas, show="headings") # La subventana es donde aparecerá, las columnas es su "identificador interno"
                                                                         # es como una especie de variable para llamarlas
                                                                         # el show es para que se vea como tabla, sino se vería como mapa conceptual/árbol
    # Agrega el texto de los encabezados
    for col in columnas:
        tabla.heading(col, text=col)
    # Modifica cada columna, en tamaño y posición
    tabla.column("ID", width=40, anchor="center")
    tabla.column("TITULO", width=180, anchor="center")
    tabla.column("AUTOR", width=180, anchor="center")
    tabla.column("GÉNERO", width=120, anchor="center")
    tabla.column("AÑO", width=60, anchor="center")
    tabla.column("CANTIDAD", width=50, anchor="e")

    # Inserta los datos de los libros en cada columna
    for libro in libros:
        tabla.insert("", tk.END, values=( #El "" vacio es un parametro que se llena cuando es un "mapa conceptual", así que aquí lo ponemos vacio porque es una tabla
            libro["id"],
            libro["titulo"],
            libro["autor"],
            libro["genero"],
            libro["año"],
            libro["cantidad"]
        ))
    tabla.pack(expand=True, fill="both", padx=10, pady=10) # Pa que se pueda expandir y crecer en acho y alto

    tk.Button(sub_ventana, text="Salir", font=("Arial", 10), command=sub_ventana.destroy).pack()
    


   
  