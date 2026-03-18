# creamos diccionario
# while menu:
#     muestra las opciones
#     pedimos la opcion
    
#     si opcion 1 es agregar:
#         pedimos nombre del producto
#         si ya existe avisamos que existe 
#         si no existe pedimos precio y agregamos 
        
#     si opcion 2 es actualizar precio:
#         pedimos el nombre del producto
#         si existe pedimos el nuevo precio y actualizamos
#         si no existe pedimos el precio y agregamos
#     si opcion 3 mostrar
#         recorremos diccionario 
#         mostramos cada producto con su precio 
#     si opcion 4 salir
inventario = {}
menu = 0
while menu != 4:
    print('\n---menu---')
    print('1. agregar producto')
    print('2. actualizar precio')
    print('3. mostrar todo.')
    print('4. salir')
    print('\n----------')    
    menu = int(input(' elegir opcion: '))
    if menu == 1:
        producto = input('ingresar nombre del producto')
        if producto in inventario:
            print(f'El producto {producto} ya se encuentra en el inventario')
        else:
            precio = float(input('ingrese el valor del producto: '))
            inventario[producto] = precio
            print(f'{producto} agregado con precio {precio}')
    elif menu == 2:
        producto = input('ingresar nombre del producto que desea actualizar: ')
        if producto in inventario:
            precio = float(input('ingrese el valor del producto: '))
            inventario[producto] = precio
        else:
            print('no existe')
    elif menu == 3:
        for produc, prec in inventario.items():
            print(f'el {produc} tiene un precio de {prec}')
    elif menu == 4:
        print('good bye')
        break
            