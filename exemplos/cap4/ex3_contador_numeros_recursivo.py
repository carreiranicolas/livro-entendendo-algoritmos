def contador(lista_numeros: list):
    if len(lista_numeros) == 0:
        return 0

    lista_numeros.pop()

    return 1 + contador(lista_numeros)

lista = [1, 2, 3]

print(contador(lista))