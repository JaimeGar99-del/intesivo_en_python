with open("nombres.txt", "r") as archivo:
    for i, name in enumerate(archivo, start=1):
        print(f'{i}. {name.strip()}')