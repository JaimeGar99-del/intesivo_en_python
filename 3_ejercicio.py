numeros = []

for i in range(5):
    numero = int(input('Ingresa un número: '))
    numeros.append(numero)

print(f'El mayor es: {max(numeros)}')
print(f'El menor es: {min(numeros)}')