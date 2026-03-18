# 1 creamos diccionario
# 2 menu 
#     opcion 1 agregar informacion por el usuario
#         nombre
#         telefono
#         Correo 
#     opcion 2 buscar por el nombre
#     opcion 3 salir
# 3 opcion 1
#     pedimos nombre
#     recorremos diccionario y comprabamos si esta
#     si existe avisamos
#     si no existe agregamos
#         pedimos telefono
#         agregamos telefono al nombre
#         y pedimos correo y agregamos
# 4 opcion 2
#     pedimos nombre
#     recorremos el diccionario buscando el nombre
#     si esta imprimimos los datos
#     si no esta avisamos que no existe 
# 5 salimos
agenda = {}
opcion = 0
while  opcion !=3:
    print('\n---menu---')
    print('1. agregar contacto')
    print('2. buscar contacto')
    print('3. salir')
    print('\n----------')
    opcion = int(input('ingresar eleccion: '))   
    if opcion == 1:
        nombre_contacto = input('ingrear nombre del contacto: ')
        if nombre_contacto in agenda:
            print('contacto ya existente')
        else:
            telefono_contacto = int(input('ingresar numero de contacto: '))
            correo_contacto = input('ingresar correo de contacto')
            agenda[nombre_contacto] = {
                'telefono': telefono_contacto,
                'correo': correo_contacto
            }
            print('contacto creado')
    elif opcion == 2:
        nombre_contacto = input('ingrear nombre del contacto: ')
        if nombre_contacto in agenda:
            datos = agenda[nombre_contacto]
            print(f'el contacto {nombre_contacto} con telefono:{datos["telefono"]} y correo: {datos["correo"]}')
        else:
            print('contacto no existe')    
    elif opcion == 3:
        print('goodbye')           