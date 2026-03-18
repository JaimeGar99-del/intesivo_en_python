counter_name = 0
with open('nombres.txt', 'r') as archivo:
    for name in archivo:
        counter_name +=1
print(f'hay {counter_name} nombres guardados en el archivo')