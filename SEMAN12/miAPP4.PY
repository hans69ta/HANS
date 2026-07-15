from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

window = Tk()

window.title("Datos")

window.resizable(False, False)
window.geometry('600x400')
messagebox.askyesno('Datos', 'Desea continuar')

Titulo = Label(window, text="Registro de Datos", fg="blue", font=("Verdana", 24)).place(x=160, y=20)

nombre = Label(window, text="Nombre", fg="black", font=("Verdana", 18)).place(x=50, y=100)
txt = Entry(window, width=20).place(x=200, y=110)

apellido = Label(window, text="Apellidos", fg="black", font=("Verdana", 18)).place(x=50, y=140)
txt1 = Entry(window, width=20).place(x=200, y=150)

Sexo = Label(window, text="Sexo", fg="black", font=("Verdana", 18)).place(x=50, y=180)
rad1 = Radiobutton(window, text='M', font=("Verdana", 16), value=1).place(x=200, y=180)
rad2 = Radiobutton(window, text='F', font=("Verdana", 16), value=2).place(x=260, y=180)

try:
    img = Image.open(r"C:\Users\HANS\Downloads\IMAGENES\8853d622-efea-41df-9bf5-81c7668cea49.jpg")
    img = img.resize((120, 120))
    photo_img = ImageTk.PhotoImage(img)
    Label(window, image=photo_img).place(x=420, y=80)
except FileNotFoundError:
    print("Error: La imagen no se encontró. Verifica la ruta del archivo.")

window.mainloop()