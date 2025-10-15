import tkinter as tk
from tkinter import *
import pandas as pd

# --- Ventana principal ---
root = tk.Tk()
root.title("Zaki Hoodies")
root.geometry("900x600")

# --- Cargar datos del inventario ---
inventaryData = pd.read_csv('InventarioZaki.csv', index_col="ID")
inventario = inventaryData["Modelo"].dropna().tolist()  # lista de modelos

# --- Función: Venta con promoción ---
def onOffer():
    newWindow = tk.Toplevel(root)
    newWindow.title("Venta con promoción") 
    newWindow.geometry("900x600")

    tk.Label(newWindow, text="Selecciona la Hoodie", font=("Arial", 14, "bold")).pack(pady=10)
    frame_canvas = tk.Frame(newWindow)
    frame_canvas.pack(fill="both", expand=True, padx=10, pady=10)
    canvas = tk.Canvas(frame_canvas)
    scrollbar = tk.Scrollbar(frame_canvas, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Diccionario para guardar los estados de los checkbuttons
    check_vars = {}

    # Crear Checkbuttons dinámicamente desde el CSV
    for modelo in inventario:
        var = tk.BooleanVar()
        chk = tk.Checkbutton(scrollable_frame, text=modelo, variable=var, anchor="w", justify="left", width=40)
        chk.pack(anchor="w", padx=10, pady=2)
        check_vars[modelo] = var

    # Función interna para mostrar la selección
    def mostrar_seleccion():
        seleccionados = [m for m, v in check_vars.items() if v.get() == 1]
        if seleccionados:
            tk.messagebox.showinfo("Modelos seleccionados", "\n".join(seleccionados))
        else:
            tk.messagebox.showwarning("Atención", "No seleccionaste ningún modelo.")

    # Botón para mostrar selección
    tk.Button(newWindow, text="Confirmar selección", command=mostrar_seleccion).pack(pady=20)

# --- Función: Venta sin promoción ---
def ofOffer():
    newWindow = tk.Toplevel(root)
    newWindow.title("Venta sin promoción") 
    newWindow.geometry("900x600")
    tk.Label(newWindow, text="Selecciona la Hoodie", font=("Arial", 14, "bold")).pack(pady=10)
    frame_canvas = tk.Frame(newWindow)
    frame_canvas.pack(fill="both", expand=True, padx=10, pady=10)
    canvas = tk.Canvas(frame_canvas)
    scrollbar = tk.Scrollbar(frame_canvas, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Diccionario para guardar los estados de los checkbuttons
    check_vars = {}

    # Crear Checkbuttons dinámicamente desde el CSV
    for modelo in inventario:
        var = tk.BooleanVar()
        chk = tk.Checkbutton(scrollable_frame, text=modelo, variable=var, anchor="w", justify="left", width=40)
        chk.pack(anchor="w", padx=10, pady=2)
        check_vars[modelo] = var

            # Función interna para mostrar la selección
    def mostrar_seleccion():
        seleccionados = [m for m, v in check_vars.items() if v.get() == 1]
        if seleccionados:
            tk.messagebox.showinfo("Modelos seleccionados", "\n".join(seleccionados))
        else:
            tk.messagebox.showwarning("Atención", "No seleccionaste ningún modelo.")

    # Botón para mostrar selección
    tk.Button(newWindow, text="Confirmar selección", command=mostrar_seleccion).pack(pady=20)

# --- Etiquetas principales ---
labelPrimary = tk.Label(root, text="¡Seleccionemos la venta!", font=("Arial", 16, "bold"))
labelPrimary.pack(pady=20)

# --- Botones principales ---
tk.Button(root, text="Individual", command=ofOffer, width=20).pack(pady=10)
tk.Button(root, text="Promoción", command=onOffer, width=20).pack(pady=10)
tk.Button(root, text="Cerrar App", command=root.destroy, width=20).pack(pady=20)

# --- Ejecutar aplicación ---
root.mainloop()
