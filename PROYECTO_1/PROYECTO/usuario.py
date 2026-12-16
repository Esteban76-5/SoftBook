import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
import json
from PIL import Image, ImageTk
from menu import ventana_administrador, ventana_cliente
from generador import ventana_generador_usuarios, ventana_generador_libro

# Esta función carga los usuarios guardados en usuarios.json
def cargar_usuario():
    try:
        with open("usuarios.json", "r", encoding="utf-8") as archivo:
            usuarios = json.load(archivo)
    except FileNotFoundError:
        usuarios = []
    return usuarios

# Esta función guarda en un archivo json la lista de diccionarios de usuarios
def guardar_usuario(usuarios):
    with open("usuarios.json", "w", encoding="utf-8") as archivo:
        json.dump(usuarios, archivo, indent=4, ensure_ascii=False)

# Esta función es la que ayuda a poner la foto de la pantalla de registro
def imagen_softbook(): 
    imagen = Image.open("imagensoftbook.png")
    imagen = imagen.resize((200, 200))
    imagen_tk = ImageTk.PhotoImage(imagen)
    return imagen_tk

# Esta en la ventana de registro que se abre cuando se da a "registrar" en caso de que el usuario no lo esté
def ventana_registro(ventana, usuarios):
    sub_ventana = tk.Toplevel(ventana)
    sub_ventana.title("Registro de usuario")
    sub_ventana.geometry("350x250")
    sub_ventana.config(bg="#F5EBD0")

    tk.Label(sub_ventana, text="Introducir nombre de usuario", bg="#F5EBD0", font=("Arial", 11)).pack()
    nombre_entry = tk.Entry(sub_ventana, font=("Arial", 10))
    nombre_entry.pack(pady=10)

    tk.Label(sub_ventana, text="Introducir contraseña", bg="#F5EBD0", font=("Arial", 11)).pack()
    contra_entry = tk.Entry(sub_ventana, font=("Arial", 10), show="*")
    contra_entry.pack(pady=10)

    opciones = ["Administrador", "Cliente"]

    rol1 = ttk.Combobox(sub_ventana, values=opciones, state="readonly", font=("Arial", 10)) # Esta es una lista desplegable de roles que dependiendo del rol se abrirá un menú u otro
    rol1.set("Seleccione un rol")                                                           # el readonly es pa que el usuario no escriba nada, y el set es un valor predeterminado
    rol1.pack()

    def registrar():
        nombre = nombre_entry.get().strip()
        contrasena = contra_entry.get().strip()
        rol = rol1.get()

        # Conjunto de validaciones
        if not nombre or not contrasena:
             messagebox.showerror("Error", "Recuerde rellenar todos los datos")
             sub_ventana.destroy()
             return

        if not rol in opciones:
            messagebox.showerror("Error", "Recuerde seleccionar un rol") # En caso de escoger el valor predeterminado, aquí se descarta porque no está en la lista de oopciones
            sub_ventana.destroy()
            return

        if any(nombre == i["nombre"] for i in usuarios):
             messagebox.showerror("Error", "Ya existe un usuario con ese nombre")
             sub_ventana.destroy()
             return

        if rol == "Administrador":
          contra_admin = simpledialog.askstring("Confirmar", "Introducir contraseña para Administrador:", show="*", parent=sub_ventana)
          sub_ventana.destroy()
          assert contra_admin == "1234", messagebox.showerror("Error", "Contraseña de administradores incorrecta")
        id_usu = len(usuarios) + 1
        for usuario in usuarios:
            if id_usu == usuario["id"]:
                id_usu += 1
                
        sub_ventana.destroy()
        usuarios.append({"id": id_usu, "nombre": nombre, "contrasena": contrasena, "rol": rol}) # Guardar datos en la lista
        messagebox.showinfo("Éxito",  "Usuario registrado con éxito")
        guardar_usuario(usuarios)
        
        
    # Botones
    tk.Button(sub_ventana, text="Registrar", font=("Arial", 10), command=registrar).pack(pady=10)
    tk.Button(sub_ventana, text="Salir", font=("Arial", 10), command=sub_ventana.destroy).pack()

# Ventana de inicio de sesión
def ventana_iniciar_sesion(ventana, usuarios):  

    sub_ventana = tk.Toplevel(ventana)
    sub_ventana.title("Inicio de sesión")
    sub_ventana.geometry("300x200")
    sub_ventana.config(bg="#F5EBD0")

    tk.Label(sub_ventana, text="Introducir nombre de usuario", bg="#F5EBD0", font=("Arial", 11)).pack()
    nombre_entry = tk.Entry(sub_ventana, font=("Arial", 10))
    nombre_entry.pack(pady=10)

    tk.Label(sub_ventana, text="Introducir contraseña", bg="#F5EBD0", font=("Arial", 11)).pack()
    contra_entry = tk.Entry(sub_ventana, font=("Arial", 10), show="*")
    contra_entry.pack(pady=10)

    # Validación de que el usuario exista
    def validacion():
        nombre = nombre_entry.get().strip()
        contrasena = contra_entry.get().strip()
        if not any(i["nombre"] == nombre and i["contrasena"] == contrasena for i in usuarios):
             messagebox.showwarning("Usuario no encontrado", "Usuario o contraseña incorrecto")
             sub_ventana.destroy()
             return

        messagebox.showinfo("Éxito", "Inicio de sesión éxitoso")
            
        # Dependiendo del rol del usuario, se abrirá un menú u otro
        # De aquí depende el proyecto, porque aquí se pueden ejecutar todas las demás funciones de la carpeta
        # Lo hice así porque sino luego es dificil acceder al nombre o rol de la persona que ha ingresado

        if any(i["nombre"] == nombre and i["rol"] == "Administrador" for i in usuarios):
            ventana.destroy()
            # Ventana nueva que tendremos para ahora sí el menú principal
            ventana_nueva = tk.Tk()
            ventana_nueva.title("Softbook - Inicio")
            ventana_nueva.geometry("600x450")
            ventana_nueva.config(bg="#F5EBD0")
            # Menú del administrador, ve al archivo menu.py para ver que hace
            ventana_administrador(ventana_nueva, nombre)

        elif any(i["nombre"] == nombre and i["rol"] == "Cliente" for i in usuarios):
            ventana.destroy()
            ventana_nueva = tk.Tk()
            ventana_nueva.title("Softbook - Inicio")
            ventana_nueva.geometry("600x400")
            ventana_nueva.config(bg="#F5EBD0")

            # Menú del administrador, ve al archivo menu.py para ver que hace
            ventana_cliente(ventana_nueva, nombre)
            

    tk.Button(sub_ventana, text="Iniciar sesión", font=("Arial", 10), command=validacion).pack()
    tk.Button(sub_ventana, text="Salir", font=("Arial", 10), command=sub_ventana.destroy).pack(pady=10)

# Ventana del registro/Iniciosesión, es la primera que se abre ya que esta es la función llamada por el main
def inicio_usuario():
    ventana = tk.Tk()
    ventana.title("Softbook - Inicio")
    ventana.geometry("600x400")
    ventana.config(bg="#F5EBD0")

    # Carga la lista de diccionarios de los usuarios
    usuarios = cargar_usuario()

    barra_menu = tk.Menu(ventana)
    ventana.config(menu=barra_menu)
    menu_opciones = tk.Menu(barra_menu, tearoff=0)
    menu_opciones.add_command(label="Generar usuarios aleatorios", command= lambda: ventana_generador_usuarios())
    menu_opciones.add_command(label="Generar libros aleatorios", command= lambda: ventana_generador_libro())
    barra_menu.add_cascade(label="Opciones", menu=menu_opciones)

    # Carga la foto de la portada e ícono
    imagen_tk = imagen_softbook()
    mostrar = tk.Label(ventana, image=imagen_tk)
    mostrar.pack()
    
    # Aquí se cambia el ícono, es el que está arriba a la izquierda, el pequeño
    ventana.iconphoto(True, imagen_tk)

    tk.Label(ventana, text="Bienvenido a Softbook", bg="#F5EBD0", font=("Arial", 12, "bold"), padx=10, pady=10).pack()

    # Botones
    registro_boton = tk.Button(ventana, text="Registrar usuario", font=("Arial", 10), command=lambda:ventana_registro(ventana, usuarios))
    registro_boton.pack(pady=10)
    sesion = tk.Button(ventana, text="Iniciar sesión", font=("Arial", 10), command=lambda:ventana_iniciar_sesion(ventana, usuarios))
    sesion.pack()
    tk.Button(ventana, text="Salir", font=("Arial", 10), command=ventana.destroy).pack(pady=10)
    
    ventana.mainloop()
