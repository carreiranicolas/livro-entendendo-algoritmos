def maior(lista_numeros: list):

    if len(lista_numeros) == 1:
        return lista_numeros[0]
    
    numero = lista_numeros.pop(0)


    if numero > maior(lista_numeros):
        lista_numeros[0] = numero
        return numero
    else:
        return maior(lista_numeros)

print(maior([5, 1, 4, 10, 2, 3, 200, 100, 500]))

print(maior([1,3,2]))