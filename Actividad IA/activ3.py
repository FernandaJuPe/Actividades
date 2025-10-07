"""def min_max(numeros):

    if len(numeros) > 0:
        menor = numeros[0]
        mayor = numeros[0]

        for n in numeros:
            if n < menor:
            if n > mayor:
            mayor = n
        

        return menor, mayor
    
datos = [10, 7, 45, 2, 1, 6, 9]
print(min_max(datos))"""

def encontrar_max_min(arr):
    if not arr: 
        return None, None 

    
    maximo = arr[0]
    minimo = arr[0]

    
    for elemento in arr[1:]:
        if elemento > maximo:
            maximo = elemento 
        if elemento < minimo:
            minimo = elemento 
    
    return maximo, minimo


mi_lista = [3, 1, 4, 1, 5, 9, 2, 6]
max_val, min_val = encontrar_max_min(mi_lista)
print(f"El valor máximo es: {max_val}") 
print(f"El valor mínimo es: {min_val}") 


def longitud_cadena(cadena):
    contador = 0
    for caracter in cadena: 
        contador += 1 
    return contador


mi_cadena = "Hola Mundo"
longitud = longitud_cadena(mi_cadena)
print(f"La longitud de la cadena es: {longitud}") 