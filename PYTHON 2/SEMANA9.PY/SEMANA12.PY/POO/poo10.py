import json
jsonData = '{"name": "hugo", "edad": 20}'
jsonData = json.loads(jsonData)
print(jsonData)

import json

pythonDictionary = {'nombre': 'julia', 'edad': 44, 'empleado': True}
dictionariyToJson = json.dumps(pythonDictionary)
print(dictionariyToJson)

class empleado:
    pass
    def salida(odject):
        return odject.__dict__   
abder = empleado()               
abder.nombre = "hans"
abder.edad = 20

jsonodj = json.dumps(abder, default=empleado.salida) 
print(jsonodj)
