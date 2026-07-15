#CARGAR UNA IMAGEN
from tkinter import *

root = Tk()
miframe = Frame(root, width=500, height=400)
miframe.pack()
miImagen = PhotoImage(file=r"C:\Users\HANS\Downloads\IMAGENES\Cool_jump.gif")
miImagen = miImagen.subsample(2, 2) 
Label(miframe, image=miImagen).place(x=100, y=80)

root.mainloop()

