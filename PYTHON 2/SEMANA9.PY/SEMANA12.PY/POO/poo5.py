class robot:
    pass

def mostrar_robot(titulo, rob):
    print("=" * 30)
    print(titulo.center(30)) # título centrado 
    print("=" * 30)
    print("ROBOT:   " , rob.nombre)
    print("COLOR:   " , rob.color)
    print("ALTURA:  " , str(rob.altura) + " metros")
    print("PESO:    " , str(rob.peso) + " kg")
    print("=" * 30)

# ROBOT 1
robot1 = robot()
robot1.nombre = "OPTIMUS PRIME"
robot1.color = "Negro"
robot1.altura = 6
robot1.peso = 2000

# ROBOT 2
robot2 = robot()
robot2.nombre = "R2-D2"
robot2.color = "Azul"
robot2.altura = 2
robot2.peso = 100

# MOSTRAR 
mostrar_robot("BOLETO ROBOT 1", robot1)
mostrar_robot("BOLETO ROBOT 2", robot2)
