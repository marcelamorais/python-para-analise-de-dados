# Tupla, assim como a lista, é um conjunto sequencial de valores, onde cada valor é identificado através de um índice. 
# A principal diferença entre elas é que as tuplas são imutáveis, ou seja, seus elementos não podem ser alterados.
# Dentre as utilidades das tuplas, destacam-se as operações de empacotamento e desempacotamento de valores.
# Uma tupla em Python é declarada da seguinte forma:
# nome_tupla = (valor1, valor2, ..., valorN)

# Exemplo:
tupla = (1,2,3,4,5)
print(tupla) # (1, 2, 3, 4, 5)
print(tupla[3]) # 4
# tupla[3] = 8 # Erro

# Uma ferramenta muito utilizada em tuplas é o desempacotamento, que permite atribuir os elementos armazenados em uma tupla a diversas variáveis.
# Exemplo:
numeros = (10,20,30,40,50)
a,b,c,d,e = numeros
print("a =", a, "b =", b, "c =", c, "d =", d, "e =", e) # a = 10 b = 20
print("d + e =",d+e) # d + e = 90

