# O fatiamento é uma ferramenta usada para extrair apenas uma parte dos elementos de uma string.
# nome_string[limite_inferior:limite_superior]

# Exemplo:
string = "Análise de Dados"
print(string[2:6]) # Seleciona os elementos da posição 2,3,4,5. Retornando ális

# Exercícios STRINGS:

# 1. Considere a string A = "Quem com ferro fere, será ferido".
#Que fatia corresponde a com ferro fere?

a = "Quem com ferro fere, será ferido"
print(a[5:19]) # Seleciona os elementos da posicao 5 a 19. Retornando "com ferro fere".

# 2. Escreva um programa que solicite uma frase ao usuário e escreva a frase toda em maiúscula e sem espaços em branco.

frase = input("Escreva uma frase aqui:")
print(frase.replace(" ", "").upper())
