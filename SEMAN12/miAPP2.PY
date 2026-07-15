from tkinter import *

root = Tk()
root.title("SEMANA 04")

miframe = Frame(root, width=500, height=400, bg="lightblue") 
miframe.pack()

Label(miframe, text="    HOLA, BIENVENIDO   ",
      fg="blue", font=("Verdana", 18), bg="lightblue").place(x=50, y=20)

Label(miframe, text="Nombre:",
      fg="black", font=("Verdana", 12), bg="lightblue").place(x=50, y=80)

Entry(miframe, width=30).place(x=150, y=100)

# Botón en la parte de abajo
Button(miframe, text="Aceptar", font=("Verdana", 12)).place(x=200, y=300)

root.mainloop()
