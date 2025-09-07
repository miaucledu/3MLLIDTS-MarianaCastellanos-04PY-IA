import tkinter as tk
from tkinter import messagebox

def limpiar_campos():
    txtNombre.delete(0,tk.END)
    txtApellidos.delete(0,tk.END)
    txtEdad.delete(0,tk.END)
    txtEstatura.delete(0,tk.END)
    txtTelefono.delete(0,tk.END)
    var_genero.set(0)
    txtNombre.focus()

def guardar_valores():

    nombres = txtNombre.get().strip()
    apellidos = txtApellidos.get().strip()
    edad = txtEdad.get().strip()
    estatura = txtEstatura.get().strip()
    telefono = txtTelefono.get().strip()

    #Radiobuttons para genera
    genero = ""
    
    if var_genero.get()==1:
        genero= "Hombre"
    elif var_genero.get()==2:
        genero= "Mujer"

    if not (nombres and apellidos and edad and estatura and telefono and genero):
       messagebox.showwarning("Error", "Debe completar todos los campos y seleccionar genero.")
       return

    if not edad.isdigit() or not telefono.isdigit():
        messagebox.showerror("Error", "Edad y Telefono deben ser numericos.")
        return

    try:
        float(estatura)
    except ValueError:
        messagebox.showerror("Error", "Estatura debe ser un valor numerico.")
        return

    datos = (f"Nombres: {nombres}\n"
             f"Apellidos: {apellidos}\n"
             f"Edad: {edad} anos\n"
             f"Estatura: {estatura}\n"
             f"Telefono: {telefono}\n"
             f"Genero: {genero}")

    if messagebox.askyesno("Confirmar", f"Desea guardar estos datos\n\n{datos}"):
        with open("042025Datos.txt", "a", encoding="utf-8") as archivo:
            archivo.write("---- Nuevo Registro ----\n")
            archivo.write(datos + "\n\n")

        messagebox.showinfo("Exito", "Datos guardados correctamente.")
        limpiar_campos()

    
    txtNombre.delete(0,tk.END)
    txtApellidos.delete(0,tk.END)
    txtEdad.delete(0,tk.END)
    txtEstatura.delete(0,tk.END)
    txtTelefono.delete(0,tk.END)
    var_genero.set(0)

ventana = tk.Tk()
ventana.geometry("400x400")
ventana.title("Formulario Vr.02")
var_genero = tk.IntVar()

labels = ["Nombres", "Apellidos", "Telefono", "Edad", "Estatura"]
entries = {}

for i, texto in enumerate(labels):
    lbl = tk.Label(ventana, text=texto + ":")
    lbl.grid(row=i, column=0, padx=10, pady=5, sticky="e")
    ent = tk.Entry(ventana, width=30)
    ent.grid(row=i, column=1, padx=10, pady=5)
    entries[texto] = ent

txtNombre = entries["Nombres"]
txtApellidos = entries["Apellidos"]
txtTelefono = entries["Telefono"]
txtEdad = entries["Edad"]
txtEstatura = entries["Estatura"]

# Genero
lblGenero = tk.Label(ventana, text="Genero:")
lblGenero.grid(row=5, column=0, padx=10, pady=5, sticky="e")
rdbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1)
rdbHombre.grid(row=5, column=1, sticky="w")
rdbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2)
rdbMujer.grid(row=6, column=1, sticky="w")

# Botones
btnGuardar = tk.Button(ventana, text="Guardar", command=guardar_valores, width=15, bg="lightgreen")
btnGuardar.grid(row=7, column=0, padx=10, pady=20)

btnBorrar = tk.Button(ventana, text="Borrar", command=limpiar_campos, width=15, bg="lightcoral")
btnBorrar.grid(row=7, column=1, padx=10, pady=20)

txtNombre.focus()
ventana.mainloop()