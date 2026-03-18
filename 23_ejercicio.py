with open('nombres.txt', 'r') as archivo:
    consulta_name = input('ingresar nombre: ')
    for nombre in archivo:
        if consulta_name == nombre.strip():
            print(f'{consulta_name} esta en el archivo')
            break
    else:
        print(f'{consulta_name} no esta en el archivo')