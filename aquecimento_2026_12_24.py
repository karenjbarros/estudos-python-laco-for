"""Aquecimento de 24/12/2026: 3 acertos em 3."""


# Pergunta 1: quantos números são pares maiores que 10?
def qtd_pares_maior_dez(lista_num):
    resultado = 0
    for num in lista_num:
        if num > 10 and num % 2 == 0:
            resultado += 1
    return resultado


# Pergunta 2: texto sem espaços nas pontas e em minúsculas.
def min_sem_espaco(texto):
    return texto.lower().strip()


# Pergunta 3: palavras com mais de 5 letras.
def lista_maior_cinco(lista_palavras):
    resultado = []
    for palavra in lista_palavras:
        if len(palavra) > 5:
            resultado.append(palavra)
    return resultado
