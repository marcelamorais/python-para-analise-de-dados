"""
========================================================
ESTRUTURAS DE REPETIÇÃO EM PYTHON
========================================================

📌 O que são estruturas de repetição?
São estruturas que permitem executar o MESMO bloco de
código várias vezes, enquanto uma condição for atendida
ou enquanto houver itens para percorrer.

Em Python, usamos principalmente:
- while
- for

Essas estruturas evitam repetição manual de código.
========================================================
"""

# ======================================================
# 1️⃣ LAÇO WHILE
# ======================================================

"""
O laço while executa um bloco de código ENQUANTO
uma condição for verdadeira.

⚠️ Atenção: se a condição nunca se tornar falsa,
o programa entra em LOOP INFINITO.
"""

print("🔹 Exemplo WHILE")

contador = 1

while contador <= 5:
    print("Contador:", contador)
    contador += 1  # incrementa o contador

print("Fim do while")


# ======================================================
# 2️⃣ EXEMPLO PRÁTICO COM WHILE
# ======================================================

print("\n🔹 Exemplo while com validação")

senha = ""
senha_correta = "1234"

while senha != senha_correta:
    senha = input("Digite a senha: ")

print("Acesso permitido ✅")


# ======================================================
# 3️⃣ LAÇO FOR
# ======================================================

"""
O laço for é usado para percorrer sequências,
como listas, strings ou intervalos numéricos.

É muito comum usar o for com a função range().
"""

print("\n🔹 Exemplo FOR com range")

for i in range(1, 6):
    print("Número:", i)


# ======================================================
# 4️⃣ EXEMPLO FOR COM LISTA
# ======================================================

print("\n🔹 Exemplo FOR com lista")

frutas = ["maçã", "banana", "laranja"]

for fruta in frutas:
    print("Fruta:", fruta)


# ======================================================
# 5️⃣ EXEMPLO FOR COM STRING
# ======================================================

print("\n🔹 Exemplo FOR com string")

nome = "Python"

for letra in nome:
    print(letra)


# ======================================================
# 6️⃣ CONTROLE DE LAÇOS
# ======================================================

"""
break    → encerra o laço
continue → pula para a próxima repetição
"""

print("\n🔹 Exemplo break")

for numero in range(1, 11):
    if numero == 5:
        break
    print(numero)

print("\n🔹 Exemplo continue")

for numero in range(1, 6):
    if numero == 3:
        continue
    print(numero)


# ======================================================
# 7️⃣ COMPARAÇÃO WHILE x FOR
# ======================================================

"""
WHILE:
✔ Quando não sabemos quantas vezes irá repetir
✔ Depende de condição

FOR:
✔ Quando sabemos o número de repetições
✔ Percorre sequências
"""


# ======================================================
# 8️⃣ RESUMO FINAL
# ======================================================

"""
✔ while → repete enquanto condição for verdadeira
✔ for → percorre listas, strings ou intervalos
✔ Evitam repetição manual de código
✔ Base da lógica de programação

Repetição é pensar em automação 🧠🔁
"""
