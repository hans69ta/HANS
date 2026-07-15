import  os
os.system("cls")
def registrar_robots():
    robots = [] 
    n = int(input("Ingrese la cantidad de modelos de robots que deea registrar: "))

    for i in range(n):
        print(f"\n===== ROBOT {i+1} =====")
        nombre = input("Nombre del robot: ")
        color = input("Color del robot: ")
        altura = input("Altura del robot (en metros): ")
        peso = input("Peso del robot (en kg): ")

        robot = {
            "Nombre": nombre,
            "Color": color,
            "Altura": altura,
            "Peso": peso
        }

        robots.append(robot) 

    print("\n========== LISTA DE ROBOTS REGISTRADOS ==========")
    for i, r in enumerate(robots, start=1):
        print(f"\nRobot {i}")
        print(f"- Nombre: {r['Nombre']}")
        print(f"- Color: {r['Color']}")
        print(f"- Altura: {r['Altura']} metros")
        print(f"- Peso: {r['Peso']} kg")
    print("================================================")

registrar_robots()
