import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from catalogo import inicio_catalogo, mostrar_grafica_catalogo, mostrar_grafica_encargos, mostrar_grafica_genero, tabla_usuarios, inicio_catalogo_usuario
from encargos import devolver_libro, libros_encargados, mostrar_libros_encargados
from registro_libros import inicio_registro_libro
from estadisticas import generar_reporte_pdf

def cerrar_sesion(ventana_nueva):
    from usuario import inicio_usuario
    if messagebox.askquestion("¿?", "¿Seguro que quiere cerrar sesión?") == "yes":
        ventana_nueva.destroy()
        inicio_usuario()

def cerrar_programa(ventana_nueva):
    if messagebox.askquestion("¿?", "¿Seguro que quiere cerrar el programa?") == "yes":
        ventana_nueva.destroy()
def borrar_cuenta(ventana_nueva, nombre):
    from usuario import cargar_usuario, guardar_usuario, inicio_usuario

    usuarios = cargar_usuario()

    if messagebox.askquestion("¿?", "¿Seguro que quiere borrar la cuenta?") == "yes":
        for usuario in usuarios:
            if nombre == usuario["nombre"]:
                usuarios.remove(usuario)
                guardar_usuario(usuarios)
        ventana_nueva.destroy()
        inicio_usuario()

# Función que guarda la imagen que aparece, esta es más horizontal a diferencia de la otra
def imagen_softbook_horizontal():
    imagen = Image.open("horizontal.png")
    imagen = imagen.resize((350, 250))
    imagen_tk = ImageTk.PhotoImage(imagen)
    return imagen_tk

# Función de la sub_ventana del administrador
def ventana_administrador(ventana_nueva, nombre):
    barra_menu = tk.Menu(ventana_nueva)
    ventana_nueva.config(menu=barra_menu)

    menu_opciones = tk.Menu(barra_menu, tearoff=0)
    menu_opciones.add_command(label="Gráfica catálogo", command= mostrar_grafica_catalogo)
    menu_opciones.add_command(label="Gráfica encargos", command= mostrar_grafica_encargos)
    menu_opciones.add_command(label="Gráfica géneros", command= mostrar_grafica_genero)

    menu_salida = tk.Menu(barra_menu, tearoff=0)
    menu_salida.add_command(label="Cerrar programa", command= lambda: cerrar_programa(ventana_nueva))
    menu_salida.add_command(label="Cerrar sesión", command= lambda: cerrar_sesion(ventana_nueva))
    menu_salida.add_command(label="Borrar cuenta", command= lambda: borrar_cuenta(ventana_nueva, nombre))
    
    
    barra_menu.add_cascade(label="Opciones", menu=menu_opciones)
    barra_menu.add_cascade(label="Salida", menu=menu_salida)
    
    # Aquí cargamos y ponemos ka imagen, usamos el .image porque sino no se guardaba en Tkinter
    imagen_tk = imagen_softbook_horizontal()
    mostrar = tk.Label(ventana_nueva, image=imagen_tk)
    mostrar.image = imagen_tk
    mostrar.pack()

    # Frame para meter los botones y acomodarlos con .grid
    frame = tk.Frame(ventana_nueva, bg="#F5EBD0")
    frame.pack()

    tk.Button(frame, text="Registrar libro", font=("Arial", 10), padx=12, command= lambda: inicio_registro_libro(ventana_nueva)).grid(row=0, column=0, pady=10)
    tk.Button(frame, text="Catálogo", font=("Arial", 10), padx=24, command= lambda: inicio_catalogo(ventana_nueva)).grid(row=0, column=1, pady=10)
    tk.Button(frame, text="Libros encargados", font=("Arial", 10), command= lambda: libros_encargados(ventana_nueva)).grid(row=0, column=2, pady=10)
    tk.Button(frame, text="Devolver libro", font=("Arial", 10), padx=13, command= lambda: devolver_libro(ventana_nueva)).grid(row=1, column=0, columnspan=2, padx=10, pady=10)
    tk.Button(frame, text="Usuarios", font=("Arial", 10), padx=13, command= lambda: tabla_usuarios(ventana_nueva)).grid(row=1, column=1, columnspan=2, padx=10, pady=10)
    tk.Button(frame, text="Importar PDF con estadisticas", font=("Arial", 10, "bold"), command=lambda: ventana_estadisticas(ventana_nueva)).grid(row=2, column=1, pady=10)

# Función de la sub_ventana del cliente
def ventana_cliente(ventana_nueva, nombre):
    barra_menu = tk.Menu(ventana_nueva)
    ventana_nueva.config(menu=barra_menu)

    menu_salida = tk.Menu(barra_menu, tearoff=0)
    menu_salida.add_command(label="Cerrar programa", command= lambda: cerrar_programa(ventana_nueva))
    menu_salida.add_command(label="Cerrar sesión", command= lambda: cerrar_sesion(ventana_nueva))
    menu_salida.add_command(label="Borrar cuenta", command= lambda: borrar_cuenta(ventana_nueva, nombre))
    
    
    barra_menu.add_cascade(label="Salida", menu=menu_salida)

    imagen_tk = imagen_softbook_horizontal()
    mostrar = tk.Label(ventana_nueva, image=imagen_tk)
    mostrar.image = imagen_tk
    mostrar.pack()

    frame = tk.Frame(ventana_nueva, bg="#F5EBD0")
    frame.pack()

    # Como puedes ver, tiene menos opciones, no es necesario que un cliente acceda a analiticas de la biblioteca/libreria
    tk.Button(frame, text="Catálogo", font=("Arial", 10), padx=24, command= lambda: inicio_catalogo_usuario(ventana_nueva)).grid(row=0, column=0, padx=10, pady=10)
    tk.Button(frame, text="Tus encargados", font=("Arial", 10), padx=13, command= lambda: mostrar_libros_encargados(ventana_nueva, nombre)).grid(row=0, column=1, padx=10, pady=10)
    

# sub_ventana de estadisticas para administradores
def ventana_estadisticas(ventana_nueva):
    sub_ventana = tk.Toplevel(ventana_nueva)
    sub_ventana.title("📊 Estadísticas")
    sub_ventana.geometry("450x150")
    sub_ventana.config(bg="#F5EBD0")

    tk.Label(sub_ventana, text="Panel de Estadísticas", font=("Arial", 11, "bold"), bg="#F5EBD0").pack(pady=10)

    tk.Button(sub_ventana, text="Generar reporte PDF", font=("Arial", 10), command= lambda: generar_reporte_pdf(sub_ventana)).pack(pady=10)

    tk.Label(sub_ventana, text="Las imágenes de las gráficas se guardan dentro de la carpeta", font=("Arial", 11,), bg="#F5EBD0").pack(pady=10)


