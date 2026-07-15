class robot:
    pass

robot1 = robot()
robot2 = robot()

print(robot1)
print(robot2)

# declarando una clase con atributos
class robot:
    pass

nombre = "x"
color = ''
altura = ''
peso = ''

robot1 = robot()
robot1.nombre = "OPTIMUS PRIME"
robot1.color = "negro"
robot1.altura = 6
robot1.peso = 2000

# ROBOT 1
print("=" * 30)
print("\tROBOT 1")
print("=" * 30)
print("-ROBOT:", robot1.nombre)
print("-COLOR:", robot1.color)
print("-ALTURA:", robot1.altura, "metros")
print("-PESO:", robot1.peso, "kg")
print("=" * 30)

# ROBOT 2
robot2 = robot()
robot2.nombre = "R2-D2"
robot2.color = "azul"
robot2.altura = 2
robot2.peso = 100

print("\tROBOT 2")
print("=" * 30)
print("-ROBOT:", robot2.nombre)
print("-COLOR:", robot2.color)
print("-ALTURA:", robot2.altura, "metros")
print("-PESO:", robot2.peso, "kg")
print("=" * 30)
