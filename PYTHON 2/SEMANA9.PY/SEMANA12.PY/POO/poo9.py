import json

jsonData = '{"name": "frank", "age": 39}'   # JSON corregido
jsonToPython = json.loads(jsonData)
print(jsonToPython)

#JSON 2


import json
pythonDictionary = {'name': 'bob', 'age': 44, 'isEMloyed': True}
dictionariyToJson = json.dumps(pythonDictionary)
print(dictionariyToJson)