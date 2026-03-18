def mostrar_parqueadero(parqueadero):
    print("\n--- Estado Actual del Parqueadero ---")
    for i, car in enumerate(parqueadero, 1):
        estado = car if car != 'vacio' else '[ vacío ]'
        print(f"  Puesto {i:>2}: {estado}")
cupos = 10
open("parking.txt", "a").close()
parqueadero = []
with open("parking.txt", 'r') as file:
    for linea in file:
        linea = linea.strip()
        if linea:
            parqueadero.append(linea)
    while len(parqueadero) < cupos:
        parqueadero.append('vacio')
opcion = 0
while opcion != 4:
    try:
        opcion = int(input('Escoge accion. 1: ingresar, 2: retirar, 3: mostrar, 4: salir -> '))
        if opcion == 1:
            if 'vacio' in parqueadero:
                placa = input('Ingresa la placa: ').strip().upper()
                if not placa:
                    print('La placa no puede estar vacía.')
                elif placa in parqueadero:
                    print('El carro ya está ingresado.')
                else:
                    index = parqueadero.index('vacio')
                    parqueadero[index] = placa
                    print(f'Vehículo {placa} ingresado en el lugar {index+1}.')
                    with open("parking.txt", 'w') as archivo:
                        for car in parqueadero:
                            archivo.write(car + '\n')
            else:
                print('¡Parqueadero lleno!')
            mostrar_parqueadero(parqueadero)
        elif opcion == 2:
            if parqueadero.count('vacio') != cupos:
                placa = input('Ingresa la placa a retirar: ').strip().upper()
                if placa in parqueadero:
                    index = parqueadero.index(placa)
                    parqueadero[index] = 'vacio'
                    print(f'Vehículo {placa} retirado.')
                    with open("parking.txt", 'w') as archivo:
                        for car in parqueadero:
                            archivo.write(car + '\n')
                else:
                    print('El carro no está ingresado.')
            else:
                print('El parqueadero está vacío.')
            mostrar_parqueadero(parqueadero)
        elif opcion == 3:
            mostrar_parqueadero(parqueadero)
    except ValueError:
        print("Por favor, ingresa un número válido.")
print("Programa finalizado. ¡Buen día!")