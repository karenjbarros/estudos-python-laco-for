"""Respostas corretas da rodada de 22/12/2026: 6 acertos em 10."""


# Questão 1: quantos números são ímpares?
def numeros_impares(lista_numeros):
    resultado = 0
    for numero in lista_numeros:
        if numero % 2 != 0:
            resultado += 1
    return resultado


# Questão 2: retornar a palavra em minúsculas.
def minuscula(palavra):
    return palavra.lower()


# Questão 5: nova lista só com números maiores que zero.
def lista_maior_zero(lista_numeros):
    resultado = []
    for numero in lista_numeros:
        if numero > 0:
            resultado.append(numero)
    return resultado


# Questão 6: retornar a primeira letra da palavra.
def primeira_letra(palavra):
    return palavra[0]


# Questão 9: retornar a média dos números.
def media_numeros(lista_numeros):
    media = sum(lista_numeros) / len(lista_numeros)
    return media


# Questão 10: palavras que começam com a letra "a".
def palavras_com_a(lista_palavras):
    resultado = []
    for palavra in lista_palavras:
        if palavra.lower()[0] == "a":
            resultado.append(palavra)
    return resultado
