numbers = [1,2,3,1,2,1,4,3,2,1]
repeticiones = {}
for n in numbers:
    if n in repeticiones:
        repeticiones[n] +=1
    else:
        repeticiones[n] = 1
for numero, cantidad in repeticiones.items():
    print(f'{numero} aparece {cantidad} veces')
