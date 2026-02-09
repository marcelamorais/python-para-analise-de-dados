# Exemplos:

# Encontrar a soma = 1+4+7+10+13+16+19

soma = 0
for x in range(1,20,3):
    soma = soma + x
    print('Soma =', soma)

# Notas de um aluno estão armazenadas em uma lista.
# Calcular a média dessas notas:

lista_notas = [1,2,3,4,5,6]
soma = 0
for nota in lista_notas:
    soma = soma + nota
    media = soma / len(lista_notas)
    print('Média =', media)