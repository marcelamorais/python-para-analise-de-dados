# Em Python utiliza-se quatro tipos numéricos, sendo eles:
# números inteiros = int
# números longos = long
# números decimais = float
# números complexos = complex

# Python também possui operadores aritméticos, lógicos, de comparação e de bit.
# Operadores aritméticos = soma(+), subtracao(-), multiplicacao(*), divisao(/), resto da divisão(%), potenciação(**)
# Operadores de comparacao: <(menor que), <=(menor ou igual), >(maiorque), >=(maior ou igual), ==(igual), !=(diferente)
# Operadores lógicos: not(não), and(e), or(ou)

# 1 – Escreva um programa que receba 2 valores do tipo inteiro x e y, e calcule o valor de z:
# z = (𝑥²+𝑦²)/(x²-y²)

# Exercícios NÚMEROS:

# Opção 1:
x = int(input("Digite o valor de x: "))
y = int(input("Digite o valor de y: "))
z = (x**2 + y**2) / (x - y)**2
print("O valor de z é:", z)

# Opção 2: Se x == y, o denominador será zero e o programa dará erro.
# Se quiser deixar mais robusto, pode tratar assim:
x = int(input("Digite o valor de x: "))
y = int(input("Digite o valor de y: "))
if x == y:
    print("Não é possível calcular, pois x - y = 0")
else:
    z = (x**2 + y**2) / (x - y)**2
    print("O valor de z é:", z)

# 2 – Escreva um programa que receba o salário de um funcionário (float), e retorne o resultado do novo salário com reajuste de 35%.

salario = float(input("Digite o salário do funcionário: "))
novo_salario = salario * 1.35
print("O novo salário com reajuste é: R$", novo_salario)

# Ajustar casas decimais:
print(f"O novo salário com reajuste é: R$ {novo_salario:.2f}")

