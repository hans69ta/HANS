import tkinter as tk
from tkinter import messagebox

def iniciar_sesion():
    messagebox.showinfo("Acción", "Clic en Iniciar Sesión")

def registrarse():
    #  recuperar los valores de los campos
    nombre = entry_nombre.get()
    usuario = entry_usuario.get()
    password = entry_password.get()
    confirmar_password = entry_confirmar.get()
    email = entry_email.get()

    if password != confirmar_password:
        messagebox.showerror("Error de Registro", "Las contraseñas no coinciden.")
        return

    messagebox.showinfo("Registro Exitoso", 
                        f"Nombre: {nombre}\n"
                        f"Usuario: {usuario}\n"
                        f"Email: {email}\n"
                        "¡Registro completado!")
    

# --- Configuración de la Ventana Principal ---
ventana = tk.Tk()
ventana.title("Registro de Usuario")
ventana.geometry("350x350") 

frame_cabecera = tk.Frame(ventana, bg="#B0E0E6", height=40) 
frame_cabecera.pack(fill='x')

# Título "Registrate"
label_titulo = tk.Label(frame_cabecera, text="Registrate", bg="#B0E0E6", font=("Arial", 12, "bold"), fg="#36454F")
label_titulo.pack(side='left', padx=10, pady=8)

# Botón "Iniciar Sesión"
boton_iniciar = tk.Button(frame_cabecera, text="Iniciar Sesión", command=iniciar_sesion, bg="#B0E0E6", bd=0, font=("Arial", 10, "underline"), fg="#36454F")
boton_iniciar.pack(side='right', padx=10, pady=8)

# Frame para los campos del formulario 
frame_formulario = tk.Frame(ventana, padx=20, pady=20)
frame_formulario.pack(fill='both', expand=True)

# 1. Nombre
tk.Label(frame_formulario, text="Nombre:", anchor='w', width=15).grid(row=0, column=0, pady=5, sticky='w')
entry_nombre = tk.Entry(frame_formulario, width=25)
entry_nombre.grid(row=0, column=1, pady=5)

# 2. Usuario
tk.Label(frame_formulario, text="Usuario:", anchor='w', width=15).grid(row=1, column=0, pady=5, sticky='w')
entry_usuario = tk.Entry(frame_formulario, width=25)
entry_usuario.grid(row=1, column=1, pady=5)

# 3. Password
tk.Label(frame_formulario, text="Password:", anchor='w', width=15).grid(row=2, column=0, pady=5, sticky='w')
entry_password = tk.Entry(frame_formulario, show="*", width=25) # show="*" oculta la contraseña
entry_password.grid(row=2, column=1, pady=5)

# 4. Confirmar Password
tk.Label(frame_formulario, text="Confirmar Password:", anchor='w', width=15).grid(row=3, column=0, pady=5, sticky='w')
entry_confirmar = tk.Entry(frame_formulario, show="*", width=25)
entry_confirmar.grid(row=3, column=1, pady=5)

# 5. Email
tk.Label(frame_formulario, text="Email:", anchor='w', width=15).grid(row=4, column=0, pady=5, sticky='w')
entry_email = tk.Entry(frame_formulario, width=25)
entry_email.grid(row=4, column=1, pady=5)

ventana.mainloop()
