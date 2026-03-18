# creamos diccionario
#     materias
#         nota1
#         nota2
#         nota3
# while menu
#     opcion 1 agregar materia
#         pedimos materia
#         si materia ya existe, avisamos
#         sino agregamos nueva
#     opcion 2 agregar notas:
#         pedimos materia
#         si materia no existe → avisar que no existe
#         si existe:
#             si ya tiene 3 notas → avisar que está llena
#             si no → pedir nota y agregarla 
#     opcion 3 ver promedio por materia
#         recorremos el diccionario
#         calculamos el promedio por materia
#         y mostramos el promedio por materia
#     opcion 4 salimos
materias = {}
opcion = 0
while opcion !=4:
    print('\n---menu---')
    print('1. agregar materia')
    print('2. agregar nota')
    print('3. mostrar promedios x Materia')
    print('4. salir')
    print('\n----------')
    opcion = int(input('elegir opcion: '))
    if opcion == 1:
        materia = input('ingresar materia: ').lower()
        if materia in materias:
            print(f'{materia} ya esta registrada')
        else:
            materias[materia] = []
            print('materia agregada')
    elif opcion == 2:
        materia = input('ingresar materia para subir las notas: ').lower()
        if materia in materias:
            if len(materias[materia]) >= 3: 
                print('materia llena')
            else:
                faltantes = 3 - len(materias[materia])
                for i in range(faltantes):
                    nota = float(input(f'ingresar nota {i+1}: '))
                    materias[materia].append(nota)
        else:
            print('materia no existe')
    elif opcion == 3:
        for materia, notas in materias.items():
            if len(notas) > 0:
                promedio = sum(notas) / len(notas)
                print(f'{materia}: promedio {promedio:.2f}')
            else:
                print(f'{materia}: sin notas aún')
    elif opcion == 4:
        print('goodbye')
                