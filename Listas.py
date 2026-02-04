#Listas

#Nombres=['Juan','Carla','Ricardo']
#Numero=[1,2,3,4]
#print(f'Los nombres son {Nombres[0:2]}')
#print(Numero[:3])
#print(Numero[2:])

#print(f'Esta es la lista original {Nombres}')

#respuesta1=input("¿Quieres ingresar un nuevo nombre a la lista? Si/No")

#if respuesta1 == "Si":
#    Nombres.append(input('Ingresa el nuevo nombre: '))
#    print(f'El nuevo nombre es {Nombres[-1]}')

#respuesta2=input("¿Quieres cambiar un nombre a la lista? Si/No :")
#if respuesta2 == "Si":
#    cambio = input('Ingrese el nuevo nombre: ')
#    nuevoind = int(input('Ingrese el indice: '))
#    if nuevoind in range(len(Nombres)):
#        print(f'El numero de elementos de la lista es {len(Numero)}')
#        Nombres[nuevoind]=cambio
#        for nombre in Nombres:
#            print(nombre)
#        else:
#            print("Fin")

#respuesta3=input('¿Quieres eliminar un elemento? Si/NO : ')
#if respuesta3 =='Si':
#    eliminarind=int(input("Ingrese la casilla a eliminar: "))
#    if eliminarind in range(len(Nombres)):
#        print(f'El indice {Nombres[eliminarind]} sera eliminado')
#        del Nombres[eliminarind]
#        print(f'Esta es la nueva lista {Nombres}')

#for i in range(11):
    #if i%3==0:
        #print(f'El numero del rango es {i}')

#for i in range(2,7):
#    print(f'El numero del rango entre 2 y 6 es {i}')

for i in range(3,11,2):
    print(f'El numero del rango entre 3 a 10 es {i}')
