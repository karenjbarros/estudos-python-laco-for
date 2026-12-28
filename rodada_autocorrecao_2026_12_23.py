"""Rodada de autocorreção de 23/12/2026."""


# Maior número da lista, sem usar max.
def maior_num(lista_num):
    result = 0
    for num in lista_num:
        if num > result:
            result = num
    return result


# Quantidade de vogais. A definição da lista foi corrigida pela autora.
def qtd_vogais(texto):
    result = 0
    vogais = ["a", "e", "i", "o", "u"]
    for letra in texto:
        if letra in vogais:
            result += 1
    return result


# Nova lista com cada número multiplicado por 2.
def dobro(lista_num):
    result = []
    for num in lista_num:
        result.append(num * 2)
    return result
