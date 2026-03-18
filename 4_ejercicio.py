numeros = []
numero = None
while numero !=0:
    numero = int(input('Ingresa un número: '))
    if numero != 0:
        numeros.append(numero)
print(f'Ingresaste: {len(numeros)} números')
print(f'Suma total: {sum(numeros)}')