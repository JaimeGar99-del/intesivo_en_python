tareas = []
open('tareas.txt', 'a').close()
with open('tareas.txt', 'r') as archivo:
    for linea in archivo:
        if linea.strip():
            datos = linea.strip().split(',')
            tareas.append({
                'nombre': datos[0],
                'estado': datos[1]
            })
opcion = 0
while opcion != 4:
    print('-----menu-----')
    print('1. agregar')
    print('2. marcar completada')
    print('3. mostrar pendientes')
    print('4. salir')
    print('--------------')
    opcion = int(input('Elegir opcion: '))
    if opcion == 1:
        name_tarea = input('ingresar nombre de la tarea: ')
        tareas.append({
            'nombre': name_tarea,
            'estado': 'pendiente'
        })
        with open('tareas.txt', 'w') as archivo:
            for tarea in tareas:
                archivo.write(tarea['nombre'] + ',' + tarea['estado'] + '\n')
    elif opcion == 2:
        name_tarea = input('ingresar nombre de la tarea: ')
        for tarea in tareas:
            if tarea['nombre'] == name_tarea:
                tarea['estado'] = 'completada'
                with open('tareas.txt', 'w') as archivo:
                    for t in tareas:
                        archivo.write(t['nombre'] + ',' + t['estado'] + '\n')
                print(f'{name_tarea} marcada como completada')
                break
        else:
            print('tarea no existe')
    elif opcion == 3:
        for tarea in tareas:
            if tarea['estado'] == 'pendiente':
                print(f'- {tarea["nombre"]}')
    elif opcion == 4:
        print('goodbye')