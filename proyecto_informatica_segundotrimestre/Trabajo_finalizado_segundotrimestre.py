import sqlite3
from tkinter import *
from tkinter import messagebox


def crear_bd():
    conexion = sqlite3.connect("tabla_alumnos_db")
    cursor = conexion.cursor()

    conexion.commit()
    conexion.close()

def agregar_materia():
    nombre = nombre_materia.get()
    nota = nota_examen.get()

    if nombre == "" or nota == "":
        messagebox.showerror("Error", "Completa todos los campos")
        return

    conexion = sqlite3.connect("colegio.db")
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO materia (nombre_materia, nota_examen) VALUES (?, ?)", (nombre, nota))
    conexion.commit()
    conexion.close()

    messagebox.showinfo("Éxito", "Materia agregada correctamente")
    nombre_materia.set("")
    nota_examen.set("")

def agregar_alumno():
    nombre = nombre_alumno.get()
    apellido = apellido_alumno.get()
    materia_id = id_materia.get()

    if nombre == "" or apellido == "" or materia_id == "":
        messagebox.showerror("Error", "Completa todos los campos")
        return

    conexion = sqlite3.connect("colegio.db")
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO alumnos (nombre_alumno, apellido_alumno, id_materia) VALUES (?, ?, ?)",
                   (nombre, apellido, materia_id))
    conexion.commit()
    conexion.close()

    messagebox.showinfo("Éxito", "Alumno agregado correctamente")
    nombre_alumno.set("")
    apellido_alumno.set("")
    id_materia.set("")

def mostrar_join():
    conexion = sqlite3.connect("colegio.db")
    cursor = conexion.cursor()
    cursor.execute("""
    SELECT alumnos.nombre_alumno, alumnos.apellido_alumno, materia.nombre_materia, materia.nota_examen
    FROM alumnos
    INNER JOIN materia ON alumnos.id_materia = materia.id_materia
    """)
    registros = cursor.fetchall()
    conexion.close()

    if registros:
        texto = ""
        for r in registros:
            # Concatenación clásica en lugar de f-string
            texto += r[0] + " " + r[1] + " - " + r[2] + " (Nota: " + str(r[3]) + ")\n"
        messagebox.showinfo("Listado de alumnos y materias", texto)
    else:
        messagebox.showinfo("Sin datos", "No hay alumnos cargados aún")

ventana = Tk()
ventana.title("Gestión de Alumnos - Grupo 2")
ventana.geometry("400x400")

nombre_materia = StringVar()
nota_examen = StringVar()
nombre_alumno = StringVar()
apellido_alumno = StringVar()
id_materia = StringVar()

Label(ventana, text="Nombre materia:").pack()
Entry(ventana, textvariable=nombre_materia).pack()
Label(ventana, text="Nota examen:").pack()
Entry(ventana, textvariable=nota_examen).pack()
Button(ventana, text="Agregar Materia", command=agregar_materia).pack(pady=5)

Label(ventana, text="Nombre alumno:").pack()
Entry(ventana, textvariable=nombre_alumno).pack()
Label(ventana, text="Apellido alumno:").pack()
Entry(ventana, textvariable=apellido_alumno).pack()
Label(ventana, text="ID materia:").pack()
Entry(ventana, textvariable=id_materia).pack()
Button(ventana, text="Agregar Alumno", command=agregar_alumno).pack(pady=5)

Button(ventana, text="Mostrar INNER JOIN", command=mostrar_join).pack(pady=10)

crear_bd()
ventana.mainloop()
