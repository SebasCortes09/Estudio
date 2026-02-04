#WHILE




#numero=int(input("Ingrese el numero"))
#while numero == 2 :
#    print("El numero es 2")
#else:
#    print("El numero no es 2")

#numero=0
#max=int(input("Ingresa el valor maximo: "))
#while numero<=max:
#    print(numero)
#    numero +=1
#else:
#    print("El numero es mayor a ",max)

#numero=int(input("Define el rango mayor: "))
#in=int(input("Define el rango menor:"))
#while numero>=min:
#    print(numero)
#    numero -=1
#else :
#    print("El rango minimo es mayor al rango mayor")


#FOR

#cadena="Hola"
#for variable in cadena:
#    print(variable)
#else:
#    print("Fin ciclo for")

#for letra in "Holanda":
#    if letra=="a":
#        print(f'Lerea encontrada: {letra}')
#        break
#else:
#    print("Fin ciclo for")

numero=int(input("Ingrese un numero: "))
#for i in range(numero):
#    if i%2 == 0:
#        print(f'El numero par es {i}')

for i in range(numero):
    if i % 2 !=0:
        continue
    print(f'El valor es {i}')