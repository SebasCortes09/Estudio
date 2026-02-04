import valor

diccionario={
    'IDE':'Integrated Develoment Enviroment',
    'OOP':'Object Oriented Programming',
    'DBMS':'Database Management System'
}
print(diccionario)
print(diccionario['IDE'])
print(diccionario.get('OOP'))
diccionario['IDE']='INTEGRATED DEVELOMENT ENVIROMENT'
print(diccionario)

for termino,valor in diccionario.items():
    print(termino,valor)
for termino in diccionario.keys():
    print(termino)
for termino in diccionario.values():
    print(termino)

print('IDE' in diccionario)

diccionario['PK']='Primary Key'
print(diccionario)

diccionario.pop('IDE')
print(diccionario)