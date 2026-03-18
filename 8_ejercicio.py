names = []
name = None

while name != 'fin':
    name = input('ingresar nombre: ').lower()
    if name == 'fin':
        break
    elif name in names:
        print('ya está en la lista.')
    else:
        names.append(name)

for n in names:
    print(n)
        