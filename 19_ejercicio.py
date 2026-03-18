names = ['jaime', 'janner', 'sharick', 'isaac', 'adriano']
with open("nombres.txt", "w") as archivo:
    for name in names:
        archivo.write(name + '\n')
print('nombres guardados')