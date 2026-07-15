import tkinter as tk
from tkinter import messagebox, scrolledtext
import sqlite3, os

db = "data/usuarios.db"
os.makedirs("data", exist_ok=True)
sqlite3.connect(db).execute(
    "CREATE TABLE IF NOT EXISTS usuarios(id INTEGER PRIMARY KEY,nombre TEXT,usuario TEXT UNIQUE,password TEXT,email TEXT UNIQUE)"
).close()

def registrar():
    n,u,p,c,e = [x.get().strip() for x in entradas]
    if "" in (n,u,p,c,e): return messagebox.showerror("Error","Completa todo.")
    if p!=c: return messagebox.showerror("Error","Las contraseñas no coinciden.")
    try:
        conn=sqlite3.connect(db)
        conn.execute("INSERT INTO usuarios(nombre,usuario,password,email) VALUES(?,?,?,?)",(n,u,p,e))
        conn.commit(); conn.close()
        for x in entradas: x.delete(0,"end")
        messagebox.showinfo("OK","Usuario registrado.")
    except: messagebox.showerror("Error","Usuario o email ya existe.")

def mostrar():
    conn=sqlite3.connect(db)
    data=conn.execute("SELECT id,nombre,usuario,email FROM usuarios").fetchall()
    conn.close()
    v=tk.Toplevel(root); v.geometry("500x300")
    t=scrolledtext.ScrolledText(v,width=60,height=15); t.pack(pady=10)
    if not data: t.insert("end","No hay usuarios.")
    else:
        t.insert("end","ID  | Nombre              | Usuario      | Email\n")
        t.insert("end","-"*70+"\n")
        for d in data:
            t.insert("end",f"{d[0]:<3} | {d[1]:<20} | {d[2]:<12} | {d[3]}\n")
    t.config(state="disabled")

root=tk.Tk(); root.title("Registro"); root.geometry("350x330")
frame=tk.Frame(root,padx=20,pady=20); frame.pack()

labels=["Nombre","Usuario","Password","Confirmar","Email"]
entradas=[]

for i,txt in enumerate(labels):
    tk.Label(frame,text=txt+":").grid(row=i,column=0,sticky="w")
    show="*" if "Password" in txt else ""
    e=tk.Entry(frame,show=show,width=25); e.grid(row=i,column=1,pady=5)
    entradas.append(e)

tk.Button(frame,text="Registrar",bg="#4CAF50",fg="white",command=registrar).grid(row=6,columnspan=2,pady=10)
tk.Button(frame,text="Mostrar Usuarios",bg="#2196F3",fg="white",command=mostrar).grid(row=7,columnspan=2)

root.mainloop()
