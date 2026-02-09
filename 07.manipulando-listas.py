# Uma lista é uma estrutura que pode ser modificada.
# Exemplos de funções utilizadas para manipular listas.

# ==============================
# MANIPULAÇÃO DE LISTAS EM PYTHON
# ==============================

# Lista inicial
numeros = [10, 3, 7, 1, 9]
print("Lista inicial:", numeros)

# ------------------------------
# len() - tamanho da lista
# ------------------------------
print("\nQuantidade de elementos (len):", len(numeros))

# ------------------------------
# min() - menor valor
# ------------------------------
print("Menor valor (min):", min(numeros))

# ------------------------------
# max() - maior valor
# ------------------------------
print("Maior valor (max):", max(numeros))

# ------------------------------
# sum() - soma dos valores
# ------------------------------
print("Soma dos valores (sum):", sum(numeros))

# ------------------------------
# append() - adiciona UM item
# ------------------------------
numeros.append(5)
print("\nApós append(5):", numeros)

# ------------------------------
# extend() - adiciona VÁRIOS itens
# ------------------------------
numeros.extend([2, 8])
print("Após extend([2, 8]):", numeros)

# ------------------------------
# del - remove pelo índice
# ------------------------------
del numeros[0]
print("\nApós del numeros[0]:", numeros)

# ------------------------------
# in - verifica existência
# ------------------------------
print("\n7 está na lista?", 7 in numeros)
print("50 está na lista?", 50 in numeros)

if 7 in numeros:
    print("✔ Número 7 encontrado na lista")

# ------------------------------
# sort() - ordena a lista
# ------------------------------
numeros.sort()
print("\nLista ordenada (sort):", numeros)

# Ordenação decrescente
numeros.sort(reverse=True)
print("Lista ordenada decrescente:", numeros)

# ------------------------------
# reverse() - inverte a ordem atual
# ------------------------------
numeros.reverse()
print("\nLista invertida (reverse):", numeros)

# ------------------------------
# DIFERENÇA ENTRE append e extend
# ------------------------------
exemplo = [1, 2, 3]
exemplo.append([4, 5])
print("\nappend([4, 5]):", exemplo)

exemplo = [1, 2, 3]
exemplo.extend([4, 5])
print("extend([4, 5]):", exemplo)
