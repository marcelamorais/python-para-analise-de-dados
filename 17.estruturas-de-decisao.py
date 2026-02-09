"""
========================================================
ESTRUTURAS DE DECISÃO EM PYTHON
========================================================

📌 O que são estruturas de decisão?
São estruturas que permitem ao programa tomar decisões
com base em condições (verdadeiras ou falsas).

Em Python, usamos principalmente:
- if
- if else
- if elif else

Essas estruturas avaliam expressões lógicas e executam
diferentes blocos de código dependendo do resultado.
========================================================
"""

# ======================================================
# 1️⃣ ESTRUTURA IF
# Executa o bloco SOMENTE se a condição for verdadeira
# ======================================================

print("🔹 Exemplo IF")

idade = 18

if idade >= 18:
    print("Você é maior de idade.")

# Se a condição for falsa, nada acontece


# ======================================================
# 2️⃣ ESTRUTURA IF ELSE
# Executa um bloco se a condição for verdadeira
# e outro se for falsa
# ======================================================

print("\n🔹 Exemplo IF ELSE")

idade = 16

if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")


# ======================================================
# 3️⃣ ESTRUTURA IF ELIF ELSE
# Usada quando há MAIS DE UMA condição possível
# ======================================================

print("\n🔹 Exemplo IF ELIF ELSE")

nota = 7.5

if nota >= 9:
    print("Excelente! Conceito A")
elif nota >= 7:
    print("Bom desempenho! Conceito B")
elif nota >= 5:
    print("Recuperação. Conceito C")
else:
    print("Reprovado. Conceito D")


# ======================================================
# 4️⃣ OPERADORES RELACIONAIS MAIS USADOS
# ======================================================

"""
>   maior que
<   menor que
>=  maior ou igual
<=  menor ou igual
==  igual
!=  diferente
"""


# ======================================================
# 5️⃣ OPERADORES LÓGICOS
# ======================================================

"""
and  → todas as condições precisam ser verdadeiras
or   → pelo menos uma condição verdadeira
not  → inverte o resultado
"""

print("\n🔹 Exemplo com operadores lógicos")

idade = 20
tem_carteira = True

if idade >= 18 and tem_carteira:
    print("Pode dirigir.")
else:
    print("Não pode dirigir.")


# ======================================================
# 6️⃣ EXEMPLO PRÁTICO COM INPUT
# ======================================================

print("\n🔹 Exemplo com entrada do usuário")

saldo = float(input("Digite seu saldo: "))

if saldo > 0:
    print("Saldo positivo 🙂")
elif saldo == 0:
    print("Saldo zerado 😐")
else:
    print("Saldo negativo 😟")


# ======================================================
# 7️⃣ RESUMO FINAL
# ======================================================

"""
✔ if → uma decisão
✔ if else → duas possibilidades
✔ if elif else → múltiplas decisões
✔ Base de qualquer lógica em programação

Aprender decisão é aprender a pensar como programador 🧠💻
"""
