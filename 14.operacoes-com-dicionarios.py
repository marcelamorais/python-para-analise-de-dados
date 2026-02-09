# ============================================================
# DICIONÁRIOS EM PYTHON — GUIA COMPLETO PARA INICIANTES
# ============================================================
# Dicionários armazenam dados no formato:
# chave : valor
#
# São muito usados para representar dados estruturados,
# como usuários, produtos, configurações, etc.
# ============================================================

# ------------------------------------------------------------
# CRIAÇÃO DE UM DICIONÁRIO SIMPLES
# ------------------------------------------------------------
usuario = {
    "nome": "Marcela",
    "idade": 33,
    "profissao": "Analista de Dados",
    "cidade": "São Paulo"
}

print("Dicionário inicial:")
print(usuario)

print("\n==================================")

# ------------------------------------------------------------
# OPERADOR "in" — VERIFICAR SE UMA CHAVE EXISTE
# ------------------------------------------------------------
print("A chave 'nome' existe?")
print("nome" in usuario)  # True

print("\nA chave 'salario' existe?")
print("salario" in usuario)  # False

print("\n==================================")

# ------------------------------------------------------------
# MÉTODO keys() — RETORNA TODAS AS CHAVES
# ------------------------------------------------------------
print("Chaves do dicionário:")
print(usuario.keys())

print("\nChaves como lista:")
print(list(usuario.keys()))

print("\n==================================")

# ------------------------------------------------------------
# MÉTODO values() — RETORNA TODOS OS VALORES
# ------------------------------------------------------------
print("Valores do dicionário:")
print(usuario.values())

print("\nValores como lista:")
print(list(usuario.values()))

print("\n==================================")

# ------------------------------------------------------------
# MÉTODO items() — CHAVE + VALOR
# ------------------------------------------------------------
# O items() retorna pares (chave, valor)
# Muito usado em loops

print("Itens do dicionário (chave e valor):")
print(usuario.items())

print("\n==================================")

# ------------------------------------------------------------
# LOOP COM FOR USANDO items()
# ------------------------------------------------------------
# Percorrendo o dicionário inteiro

print("Percorrendo o dicionário com for:")
for chave, valor in usuario.items():
    print(f"{chave}: {valor}")

print("\n==================================")

# ------------------------------------------------------------
# MÉTODO get() — ACESSO SEGURO A VALORES
# ------------------------------------------------------------
# get() evita erro caso a chave não exista
# Se a chave não for encontrada, retorna None (ou um valor padrão)

print("Acessando 'nome' com get():")
print(usuario.get("nome"))

print("\nTentando acessar 'salario' com get():")
print(usuario.get("salario"))  # None

print("\nUsando valor padrão caso a chave não exista:")
print(usuario.get("salario", "Não informado"))

print("\n==================================")

# ------------------------------------------------------------
# COMANDO del — REMOVER UMA CHAVE
# ------------------------------------------------------------
print("Removendo a chave 'cidade'")
del usuario["cidade"]

print("\nDicionário após remoção:")
print(usuario)

print("\n==================================")

# ------------------------------------------------------------
# EXEMPLO COM CONDIÇÃO PARA EVITAR ERRO
# ------------------------------------------------------------
if "salario" in usuario:
    del usuario["salario"]
else:
    print("A chave 'salario' não existe, nada foi removido.")

print("\n==================================")

# ------------------------------------------------------------
# DICIONÁRIO ANINHADO (DICIONÁRIO DENTRO DE DICIONÁRIO)
# ------------------------------------------------------------
# Muito comum em APIs, JSONs e bancos de dados

usuario_completo = {
    "id": 1,
    "dados_pessoais": {
        "nome": "Marcela",
        "idade": 33
    },
    "profissional": {
        "cargo": "Analista de Dados",
        "senioridade": "Pleno"
    },
    "habilidades": ["Python", "SQL", "Power BI"]
}

print("Dicionário aninhado:")
print(usuario_completo)

print("\n==================================")

# ------------------------------------------------------------
# ACESSANDO DADOS DO DICIONÁRIO ANINHADO
# ------------------------------------------------------------
print("Nome do usuário:")
print(usuario_completo["dados_pessoais"]["nome"])

print("\nCargo do usuário:")
print(usuario_completo["profissional"]["cargo"])

print("\nHabilidades:")
print(usuario_completo["habilidades"])

print("\n==================================")

# ------------------------------------------------------------
# LOOP EM DICIONÁRIO ANINHADO
# ------------------------------------------------------------
print("Percorrendo dados pessoais:")
for chave, valor in usuario_completo["dados_pessoais"].items():
    print(f"{chave}: {valor}")

print("\n==================================")

print("Fim do arquivo 🎉")
