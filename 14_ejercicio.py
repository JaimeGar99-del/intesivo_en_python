palabras = {}
word =None
while word != 'fin':
    word = input('ingrese nueva palabra: ')
    if word != 'fin':
        if word in palabras:
            palabras[word] += 1
        else:
            palabras[word] = 1
for w, re in palabras.items():
    print(f'{w} aparece {re} veces')