"""

1 – Dada a lista numeros = [5, 7, 2, 9, 4, 1, 3], escreva um programa que imprima as seguintes informações:
a) tamanho da lista.
b) maior valor da lista.
c) menor valor da lista.
d) soma de todos os elementos da lista.
e) lista em ordem crescente.
f) lista em ordem decrescente.

2 – Gere uma lista de contendo os múltiplos de 3 entre 1 e 50.

"""

# Resposta 1:

numeros = [5, 7, 2, 9, 4, 1, 3]
print(len(numeros))
print(min(numeros))
print(max(numeros))
print(sum(numeros))
print(numeros.sort())
print(numeros.reverse())

numeros2 = [1,2,3,4,5,6]
print(numeros2.sort())
print(numeros2.reverse())

# Forma correta de usar sort() e reverse()

# Opção 1 — usar o método e depois imprimir a lista
numeros3 = [6, 3, 1, 5, 2, 4]
numeros3.sort()
print("Lista ordenada:", numeros3)
numeros3.reverse()
print("Lista invertida:", numeros3)

# Opção 2 — usando sorted() (retorna uma nova lista)
# Se você quer imprimir direto, use sorted():
numeros4 = [6, 3, 1, 5, 2, 4]
print("Lista ordenada:", sorted(numeros4))
print("Lista original permanece:", numeros4)
# sorted() retorna uma nova lista
# sort() altera a lista original

"""
Regra de ouro para lembrar:
.sort()     -> altera a lista | retorna None
.reverse()  -> altera a lista | retorna None
sorted()    -> NÃO altera a lista | retorna nova lista

"""

# Resposta 2:
# Gere uma lista de contendo os múltiplos de 3 entre 1 e 50.

# Usando range() (forma mais direta)]
lista = list(range(3,51,3))
print(lista)

# Usando for + condição (didático para iniciantes)

multiplos_de_3 = []

for numero in range(1, 51):
    if numero % 3 == 0:
        multiplos_de_3.append(numero)

print(multiplos_de_3)
