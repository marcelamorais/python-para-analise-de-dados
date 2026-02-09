# Lista é um conjunto de valores, onde cada valor é identificado por um índice.
# O primeiro se inicia com 0.

# Em Python uma lista é declarada seguindo a seguinte estrutura:
# lista = [valor1, valor2, valor3, ..., valorN]

# Uma lista pode ter valores de qualquer tipo, incluindo outra lista.
# Exemplo:

lista = [1, "Aldair", 2, "Marcela", 3, "Thauane"]
print(lista[1]) # Retorna a string com o nome Aldair.
print(lista[3]) # Retorna a string com o nome Marcela.
print(lista[5]) # Retorna a string com o nome Thauane.
print(lista[0]) # Retorna o número 1.

# É possível alterar um elemento da lista.
# Exemplo:

lista[2] = "Novo Valor"
print(lista) # Retorna: [1, 'Aldair', 'Novo Valor', 'Marcela', 3, 'Thauane']

# Acessar um índice que não existe, resultará em erro
# Exemplo

print(lista[6])