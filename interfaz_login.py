# interfaz_login.py
# Interfaz gráfica básica con Tkinter para login/registro

import tkinter as tk
from tkinter import messagebox
import login

def iniciar():
    correo = entry_correo.get()
    contra = entry_contra.get()
    ok, msg = login.iniciar_sesion(correo, contra)
    if ok:
        messagebox.showinfo("Login", msg)
    else:
        messagebox.showerror("Login", msg)

def registrar():
    correo = entry_correo.get()
    contra = entry_contra.get()
    ok, msg = login.registrar_usuario(correo, contra)
    if ok:
        messagebox.showinfo("Registro", msg)
    else:
        messagebox.showerror("Registro", msg)

ventana = tk.Tk()
ventana.title("Login simple")
ventana.geometry("300x200")

tk.Label(ventana, text="Correo:").pack()
entry_correo = tk.Entry(ventana)
entry_correo.pack()

tk.Label(ventana, text="Contraseña:").pack()
entry_contra = tk.Entry(ventana, show="*")
entry_contra.pack()

tk.Button(ventana, text="Iniciar Sesión", command=iniciar).pack(pady=5)
tk.Button(ventana, text="Registrarse", command=registrar).pack(pady=5)

ventana.mainloop()
