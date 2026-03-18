paises = {
    'colombia': 'bogota',
    'francia': 'paris',
    'japon': 'tokio'
}
consult_pais = input('ingresar un pais: ').lower()
if consult_pais in paises:
    print(paises[consult_pais])
else:
    print('no existe')
    
