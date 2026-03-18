notas = []
open('notas.txt', 'a').close()
with open('notas.txt', 'r') as archivo:
    for linea in archivo:
        if linea.strip():
            notas.append(float(linea.strip()))

for i in range(5):
    nota = float(input(f'ingresar nota {i+1}: '))
    notas.append(nota)

with open('notas.txt', 'w') as archivo:
    for nota in notas:
        archivo.write(str(nota) + '\n')

print(f'promedio: {sum(notas) / len(notas):.2f}')