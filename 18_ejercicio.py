inventario = {}
opcion = 0
while opcion != 4:
    print('-----menu-----')
    print('1. agregar producto')
    print('2. actualizar cantidad')
    print('3. mostrar total')
    print('4. salir')
    print('--------------')
    opcion = int(input('elegir opcion: '))
    if opcion == 1:
        name_producto = input('ingresar nombre del producto: ')
        if name_producto in inventario:
            print(f'{name_producto} ya existe')
        else:
            cantidad_producto = int(input('ingresar cantidad producto: '))
            precio_producto = float(input('ingresar precio producto: '))
            inventario[name_producto] = {
                'cantidad': cantidad_producto,
                'precio': precio_producto
            }
            print('Producto registrado correctamente')
    elif opcion == 2:
        name_producto = input('ingresar nombre del producto: ')
        if name_producto in inventario:
            cantidad_producto = int(input('ingresar cantidad producto: '))
            inventario[name_producto]['cantidad'] = cantidad_producto
        else:
            print('el producto no existe')
    elif opcion ==3:
        total = 0
        for name_producto in inventario:
            datos = inventario[name_producto]
            total += datos['cantidad'] * datos['precio']
        print(f'valor total del inventario: {total:.2f}')
    else:
        print('goodbye')
    