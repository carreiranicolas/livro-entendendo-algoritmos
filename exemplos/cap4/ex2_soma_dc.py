def soma(lista_numeros: list):
    if len(lista_numeros) == 1:
        return lista_numeros[0]

    if len(lista_numeros) == 0:
        return 0

    numero = lista_numeros.pop(0)

    return numero + soma(lista_numeros)
