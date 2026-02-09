# Programa para calcular a média de um aluno
# O aluno será aprovado se a média for maior ou igual a 6

# Entrada das notas
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

# Cálculo da média
media = (nota1 + nota2) / 2

# Exibição da média
print(f"Média do aluno: {media}")

# Estrutura de decisão
if media >= 6:
    print("Aluno aprovado ✅")
else:
    print("Aluno reprovado ❌")

# O que esse código faz: Lê duas notas. Calcula a média. Usa if / else para decidir:
# ✅ Aprovado → média ≥ 6 ❌ Reprovado → média < 6

# Refaça o exercício acima.
# Identificando o conceito aprovado (média superior a 6), exame (média entre 4 e 6) ou reprovado (média inferior a 4).

# Entrada das notas
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

# Cálculo da média
media = (nota1 + nota2) / 2

# Exibição da média
print(f"Média do aluno: {media}")

# Estrutura de decisão
if media >= 6:
    print("Aluno aprovado!")
elif media >= 4:
    print("Aluno em exame (recuperação)")
else:
    print("Aluno reprovado!")