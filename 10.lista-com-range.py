# A função range() define um intervalo de valores inteiros.
# Associada a list(), cria uma lista com os valores do intervalo.

# =====================================================
# FUNÇÃO range() EM PYTHON
# =====================================================

"""
RESUMO RÁPIDO:
- range(n)        -> gera números de 0 até n-1
- range(i, n)     -> gera números de i até n-1
- range(i, n, p)  -> gera números de i até n-1, pulando de p em p
- O último valor (n) NUNCA é incluído
- Pode usar passo negativo para contagem regressiva
- range() é muito usado em loops (for) e criação de listas
"""

# =====================================================
# 1) range(n)
# Começa em 0 e vai até n-1
# =====================================================

numeros = list(range(5))
print("range(5):", numeros)
# Saída: [0, 1, 2, 3, 4]


# =====================================================
# 2) range(i, n)
# Começa em i e vai até n-1
# =====================================================

numeros = list(range(2, 8))
print("range(2, 8):", numeros)
# Saída: [2, 3, 4, 5, 6, 7]


# =====================================================
# 3) range(i, n, p)
# i = início | n = fim | p = passo
# =====================================================

numeros = list(range(0, 10, 2))
print("range(0, 10, 2):", numeros)
# Saída: [0, 2, 4, 6, 8]


# =====================================================
# 4) range com passo negativo (contagem regressiva)
# =====================================================

numeros = list(range(10, 0, -1))
print("range(10, 0, -1):", numeros)
# Saída: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]


# =====================================================
# 5) range() usado em loop for
# =====================================================

print("\nUsando range() com for:")
for i in range(5):
    print(i)


# =====================================================
# 6) Percorrendo lista usando índice com range()
# =====================================================

nomes = ["Ana", "Bruno", "Carlos"]

for i in range(len(nomes)):
    print(f"Índice {i} -> {nomes[i]}")


# =====================================================
# 7) Criando lista de múltiplos de 5
# =====================================================

multiplos_de_5 = list(range(5, 51, 5))
print("\nMúltiplos de 5:", multiplos_de_5)


# =====================================================
# 8) Diferença entre range e list
# =====================================================

r = range(3, 9)
print("\nObjeto range:", r)
print("Convertido para lista:", list(r))
