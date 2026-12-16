# estadisticas.py
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from datetime import datetime
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Image
)
from registro_libros import cargar_libros
from catalogo import cargar_encargos


# ================= GRÁFICAS EN PANTALLA =================

def estadisticas_generales():
    from usuario import cargar_usuario

    usuarios = cargar_usuario()
    libros = cargar_libros()
    encargos = cargar_encargos()

    total_libros = len(libros)
    total_usuarios = len(usuarios)
    total_encargos = len(encargos)

    messagebox.showinfo(
        "Resumen de estadísticas",
        f"📘 Libros en catálogo: {total_libros}\n"
        f"👤 Usuarios registrados: {total_usuarios}\n"
        f"📦 Libros encargados: {total_encargos}"
    )

# ================= GENERAR PDF =================

def generar_reporte_pdf(sub_ventana):
    from usuario import cargar_usuario
    """Genera un documento PDF con todas las estadísticas"""
    usuarios = cargar_usuario()
    libros = cargar_libros()
    encargos = cargar_encargos()

    if not usuarios:
        messagebox.showerror("Error", "No hay usuarios para generar el reporte.")
        return

    nombre_pdf = filedialog.asksaveasfilename(
    title="Guardar reporte como...",
    defaultextension=".pdf",
    filetypes=[("Archivo PDF", "*.pdf")],
    initialfile="Reporte_Estadisticas.pdf"
)

    if not nombre_pdf:
        messagebox.showerror("Archivo no guardado", "El reporte en PDF ha sido cancelado")
        sub_ventana.destroy()
        return

    doc = SimpleDocTemplate(nombre_pdf, pagesize=letter)
    estilos = getSampleStyleSheet()
    elementos = []

    # === TÍTULO Y FECHA ===
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    titulo = Paragraph("<b>📊 Reporte de Estadísticas - Librería SoftBook</b>", estilos["Title"])
    fecha_texto = Paragraph(f"<i>Generado el {fecha}</i>", estilos["Normal"])
    elementos.extend([titulo, fecha_texto, Spacer(1, 12)])

    # === DATOS GENERALES ===
    total_libros = len(libros)
    total_usuarios = len(usuarios)
    total_encargos = len(encargos)

    elementos.append(Paragraph("<b>Resumen general:</b>", estilos["Heading2"]))
    elementos.append(Paragraph(f"• Total de usuarios: {total_usuarios}", estilos["Normal"]))
    elementos.append(Paragraph(f"• Total de libros: {total_libros}", estilos["Normal"]))
    elementos.append(Paragraph(f"• Total de encargos: {total_encargos}", estilos["Normal"]))
    elementos.append(Spacer(1, 12))

    # === TABLA DE USUARIOS ===
    elementos.append(Paragraph("<b>Listado de usuarios registrados:</b>", estilos["Heading2"]))
    data = [["id", "Nombre", "Contraseña", "Rol"]]
    for i, u in enumerate(usuarios, start=1):
        data.append([u.get("id", ""), u.get("nombre", ""), u.get("contrasena", ""), u.get("rol", "")])

    tabla = Table(data, hAlign='LEFT')
    tabla.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.lightblue),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("BACKGROUND", (0,1), (-1,-1), colors.whitesmoke)
    ]))
    elementos.extend([tabla, Spacer(1, 12), PageBreak()])

    # Gráfica de catalogo

    ids = [str(libro["id"]) for libro in libros]
    cantidades = [libro["cantidad"] for libro in libros]

    if libros:
        # Guardar gráfico como imagen
        plt.figure(figsize=(6,4))
        plt.bar(ids, cantidades, color="#FF0000")
        plt.title("Libros dentro del catálogo")
        plt.xlabel("Id de libro")
        plt.ylabel("Cantidad")
        plt.xticks(rotation=45)
        plt.tight_layout()
        ruta_grafico = "grafico_catalogo.png"
        plt.savefig(ruta_grafico)
        plt.close()

        elementos.append(Paragraph("<b>Libros dentro del catálogo:</b>", estilos["Heading2"]))
        elementos.append(Image(ruta_grafico, width=400, height=250))
        elementos.append(Spacer(1, 12))

    libros_tem = {}
    for libro in libros:
        libros_tem[libro["id"]] = libro["cantidad"]
   
    data_catalogo = [["ID del libro", "Cantidad"]]
    for nombre, cantidad in libros_tem.items():
        data_catalogo.append([nombre, cantidad])

    tabla2 = Table(data_catalogo, hAlign='LEFT')
    tabla2.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.red),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("BACKGROUND", (0,1), (-1,-1), colors.beige)
    ]))
    elementos.extend([tabla2, Spacer(1, 12), PageBreak()])

    # === GRÁFICO: LIBROS ENCARGADOS POR USUARIO ===
    conteo = {}
    for encargo in encargos:
        usuario = encargo.get("encargado_por", "Desconocido")
        conteo[usuario] = conteo.get(usuario, 0) + 1

    if conteo:
        # Guardar gráfico como imagen
        plt.figure(figsize=(6,4))
        plt.bar(conteo.keys(), conteo.values(), color="#FF9800")
        plt.title("Libros encargados por usuario")
        plt.xlabel("Usuario")
        plt.ylabel("Cantidad")
        plt.xticks(rotation=45)
        plt.tight_layout()
        ruta_grafico2 = "grafico_encargos.png"
        plt.savefig(ruta_grafico2)
        plt.close()

        elementos.append(Paragraph("<b>Libros encargados por usuario:</b>", estilos["Heading2"]))
        elementos.append(Image(ruta_grafico2, width=400, height=250))
        elementos.append(Spacer(1, 12))

    data_encargos = [["Usuario", "Libros encargados"]]
    for nombre, cantidad in conteo.items():
        data_encargos.append([nombre, cantidad])

    tabla2 = Table(data_encargos, hAlign='LEFT')
    tabla2.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.orange),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("BACKGROUND", (0,1), (-1,-1), colors.beige)
    ]))
    elementos.extend([tabla2, Spacer(1, 12), PageBreak()])

    # Gráfica de géneros
    datos = {}
    for libro in libros:
        if libro["genero"] not in datos:
            datos[libro["genero"]] = 0

        datos[libro["genero"]] += libro["cantidad"]
    generos = list(datos.keys())
    cantidades2 = list(datos.values())

    if libros:
        plt.figure(figsize=(6,4))
        plt.bar(generos, cantidades2, color="#8F00FF")
        plt.title("Géneros dentro del catálogo")
        plt.xlabel("Géneros de libros")
        plt.ylabel("Cantidad")
        plt.xticks(rotation=45)
        plt.tight_layout()
        ruta_grafico = "grafico_generos.png"
        plt.savefig(ruta_grafico)
        plt.close()

        elementos.append(Paragraph("<b>Géneros de libros dentro del catálogo:</b>", estilos["Heading2"]))
        elementos.append(Image(ruta_grafico, width=400, height=250))
        elementos.append(Spacer(1, 12))

    libros_tem = {}
    for libro in libros:
        libros_tem[libro["genero"]] = libro["cantidad"]

    data_catalogo = [["Género", "Cantidad"]]
    for nombre, cantidad in libros_tem.items():
        data_catalogo.append([nombre, cantidad])

    tabla2 = Table(data_catalogo, hAlign='LEFT')
    tabla2.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.blueviolet),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.5, colors.grey),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("BACKGROUND", (0,1), (-1,-1), colors.beige)
    ]))
    elementos.extend([tabla2, Spacer(1, 12), PageBreak()])

    sub_ventana.destroy()

    # === PIE DE PÁGINA ===
    def pie_de_pagina(canvas, doc):
        canvas.saveState()
        canvas.setFont('Helvetica', 9)
        canvas.drawRightString(200 * mm, 10 * mm, f"Página {doc.page}")
        canvas.restoreState()

    # === GENERAR PDF ===
    doc.build(elementos, onLaterPages=pie_de_pagina, onFirstPage=pie_de_pagina)
    messagebox.showinfo("Éxito", f"📄 Reporte generado correctamente: {nombre_pdf}")
