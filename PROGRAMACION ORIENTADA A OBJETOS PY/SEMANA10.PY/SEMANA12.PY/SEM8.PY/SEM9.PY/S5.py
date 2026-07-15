class Persona:
    def __init__(self, nombre, dni, telefono):
        self.nombre = nombre
        self.dni = dni
        self.telefono = telefono

    def mostrar(self):
        print("Personal de la institución educativa")

class Docente(Persona):
    def __init__(self, nombre, dni, telefono, especialidad):
        super().__init__(nombre, dni, telefono)
        self.especialidad = especialidad

    def mostrar(self):
        print("Nombre:", self.nombre)
        super().mostrar()
        print("DNI:", self.dni)
        print("Teléfono:", self.telefono)
        print("Cargo: Docente de", self.especialidad)

class Estudiante(Persona):
    def __init__(self, nombre, dni, telefono, nota):
        super().__init__(nombre, dni, telefono)
        self.nota = nota

    def mostrar(self):
        print("Nombre:", self.nombre)
        print("DNI:", self.dni)
        print("Teléfono:", self.telefono)
        print("Nota Final:", self.nota)
        print("Rol: Estudiante delinstitución")


print("--- REGISTRO DEL DOCENTE ---")
nom_doc = input("Nombre: ")
dni_doc = input("DNI: ")
tel_doc = input("Teléfono: ")
esp_doc = input("Especialidad: ")

print("\n--- REGISTRO DEL ESTUDIANTE ---")
nom_est = input("Nombre: ")
dni_est = input("DNI: ")
tel_est = input("Teléfono: ")
nota_est = input("Nota: ")

d1 = Docente(nom_doc, dni_doc, tel_doc, esp_doc)
e1 = Estudiante(nom_est, dni_est, tel_est, nota_est)

print("\n========== RESULTADOS ==========")
print("\n--- DATOS DEL DOCENTE ---")
d1.mostrar()

print("\n--- DATOS DEL ESTUDIANTE ---")
e1.mostrar()