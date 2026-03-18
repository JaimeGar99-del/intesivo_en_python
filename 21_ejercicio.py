with open("nombres.txt", "a") as archivo:
    name = input('ingresar nombre: ')
    archivo.write(name + '\n')