# Criar um dicionário que represente uma tabela lanchonete, com produtos e preços.

lanchonete = {
    "Doce": 1.00,
    "Lanche": 6.50,
    "Refrigerante": 3.50,
    "Salgado": 4.50,
    "Suco": 3.00
}

print(lanchonete)

# Crie um dicionário com 5 nomes de alunos e suas notas.
# Escreva um programa que calcule a média nessas notas.

# ============================================================
# EXERCÍCIO: MÉDIA DE NOTAS USANDO DICIONÁRIO
# ============================================================
# Objetivo:
# 1. Criar um dicionário com nomes de alunos e suas notas
# 2. Calcular a média das notas da turma
# 3. Verificar se a turma está aprovada ou em recuperação
# 4. Avaliar também a situação individual de cada aluno
# ============================================================


# ------------------------------------------------------------
# CRIAÇÃO DO DICIONÁRIO
# ------------------------------------------------------------
# Cada chave representa o nome do aluno
# Cada valor representa a nota do aluno

nota_aluno = {
    "Aldair": 8.0,
    "Gabrielly": 7.5,
    "Marcela": 8.5,
    "Thauane": 10.0,
    "Viviane": 7.5
}

print("Notas dos alunos:")
print(nota_aluno)

print("\n===================================")


# ------------------------------------------------------------
# CÁLCULO DA MÉDIA DA TURMA
# ------------------------------------------------------------
# nota_aluno.values() -> retorna apenas as notas
# sum() -> soma todas as notas
# len() -> conta quantas notas existem
# média = soma das notas / quantidade de alunos

media = sum(nota_aluno.values()) / len(nota_aluno)

print(f"Média da turma: {media:.2f}")

print("\n===================================")


# ------------------------------------------------------------
# VERIFICAÇÃO DA SITUAÇÃO DA TURMA
# ------------------------------------------------------------
# Se a média for maior ou igual a 8, a turma está aprovada
# Caso contrário, está em recuperação

if media >= 8:
    print("Situação da turma: Aprovada!")
else:
    print("Situação da turma: Em recuperação!")

print("\n===================================")


# ------------------------------------------------------------
# AVALIAÇÃO INDIVIDUAL DOS ALUNOS
# ------------------------------------------------------------
# Percorrendo o dicionário com for + items()
# items() retorna pares: (chave, valor)

print("Situação individual dos alunos:")

for aluno, nota in nota_aluno.items():
    if nota >= 8:
        print(f"{aluno}: Aprovado")
    else:
        print(f"{aluno}: Em recuperação")
print("\n===================================")
print("Fim do programa 🎓")

# Se aparecer algo assim: “Por que não podemos usar if nota_aluno >= 8?”
# Porque nota_aluno é um dicionário, e comparações numéricas devem ser feitas com valores numéricos, não com estruturas de dados.