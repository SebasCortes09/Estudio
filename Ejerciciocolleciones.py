numeros=[]
total=0
cantidad=int(input('¿Cuantos numeros deseas agregar? :'))
inicial=0

if cantidad> inicial:
    for i in range(cantidad):
       numeros.append(int(input('Ingresa el nuevo nuemero: ')))

print(numeros)
print(sum(numeros))

invert=numeros[::-1]
print(invert)

sindupli=[]
for i in range(len(numeros)):
    if numeros[i] not in sindupli:
        sindupli.append(numeros[i])

print(sindupli)