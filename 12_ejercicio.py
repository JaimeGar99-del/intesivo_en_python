# **Ejercicio 12:** Pide al usuario 5 nombres y edades, 
# guárdalos en un diccionario. Muestra el mayor y el menor.

personas = {}
for i in range(5):
    nombre = input('ingresar nombre de la persona? ')
    edad = int(input('ingresar edad de la persona: '))
    personas[nombre] = edad
    
print(max(personas, key=personas.get))
print(min(personas, key=personas.get))