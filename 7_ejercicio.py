frutas = ['manzana', 'pera', 'mango', 'papaya', 'tamarindo']
fruta_consulta = input('elegir fruta').lower()
if fruta_consulta in frutas:
    print(f'{fruta_consulta} esta')
else:
    print(f'{fruta_consulta} no esta')