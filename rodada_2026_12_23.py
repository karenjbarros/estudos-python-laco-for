"""Respostas corretas da rodada de 23/12/2026: 7 acertos em 10."""


# Pergunta 1: quantos números são negativos?
def qtd_negativos(lista_numeros):
    resultado = 0
    for numero in lista_numeros:
        if numero < 0:
            resultado += 1
    return resultado


# Pergunta 2: retornar o texto invertido.
def texto_invertido(texto):
    return texto[::-1]


# Pergunta 3: soma dos pares maiores que 10.
def pares_maiores_dez(lista_numeros):
    resultado = []
    for numero in lista_numeros:
        if numero > 10 and numero % 2 == 0:
            resultado.append(numero)
    return sum(resultado)


# Pergunta 6: quantos números estão acima da média?
def qtd_acima_media(lista_numeros):
    media = sum(lista_numeros) / len(lista_numeros)
    resultado = 0
    for numero in lista_numeros:
        if numero > media:
            resultado += 1
    return resultado


# Pergunta 7: quantas vezes a letra "a" aparece?
def qtd_letra_a(texto):
    resultado = 0
    for letra in texto:
        if letra == "a":
            resultado += 1
    return resultado


# Pergunta 9: o texto é um palíndromo?
def palindromo(texto):
    return texto.lower() == texto.lower()[::-1]


# Pergunta 10: soma de todos os números, sem usar sum.
def soma_lista(lista_num):
    resultado = 0
    for num in lista_num:
        resultado += num
    return resultado


# Questão extra: quantos números são ímpares maiores que 10?
def qtd_impar_maior_dez(lista_num):
    result = 0
    for num in lista_num:
        if num % 2 != 0 and num > 10:
            result += 1
    return result
