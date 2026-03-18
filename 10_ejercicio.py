carrito = []
def mostrar(carrito):
    if not carrito:
        print('El carrito está vacío.')
    for c in carrito:
        print(f'- {c}')
def agregar(carrito):
    producto = input('Agregar producto: ').lower()
    if producto in carrito:
        print('Ya existe.')
    else:
        carrito.append(producto)
        print(f'{producto} agregado.')
def eliminar(carrito):
    producto = input('Eliminar producto: ').lower()
    if producto in carrito:
        carrito.remove(producto)
        print(f'{producto} eliminado.')
    else:
        print('No existe el producto.')
opcion = None
while opcion != '4':
    print('\n----- Menú -----')
    print('1: agregar')
    print('2: eliminar')
    print('3: mostrar')
    print('4: salir')
    opcion = input('Elegir opción: ')
    if opcion == '1':
        agregar(carrito)
    elif opcion == '2':
        eliminar(carrito)
    elif opcion == '3':
        mostrar(carrito)
    elif opcion == '4':
        print('¡Gracias por su compra!')