# Dicionário é um conjunto de valores, onde cada valor é associado a uma chave de acesso.
# Em Python um dicionário é declarado da seguinte forma:

#nome_dicionario = { chave1 : valor1, chave2 : valor2, chave3 : valor3,chaveN : valorN }

# Exemplo:

dicionario = {
    "acetona" : 7.99,
    "algodao" : 4.99,
    "esmalte" : 6.99,
    "outros" : "Verificar valor!"
}

print(dicionario)
print(dicionario["acetona"])

# É possível acrescentar ou modificar valores:

# Exemplo:

dicionario["acetona"] = 9.99
dicionario["item_adicionado"] = 10.99
print(dicionario)

# O valor do dicionário não possui ordem,por isso a ordem de impressão não é sempre as mesmas