# Manipulando strings em Python.
# Strings são sequências de caracteres e possuem diversos métodos embutidos para transformação, limpeza, validação e busca de texto.

# Exemplos práticos dos principais métodos de manipulação de strings em Python, com comentários explicando o que cada método faz.

# Alteração de maiúsculas e minúsculas.
texto = "Análise de Dados"
texto.lower()      # 'análise de dados'
texto.upper()      # 'ANÁLISE DE DADOS'
texto.capitalize() # 'Análise de dados'
texto.title()      # 'Análise De Dados'

# Remoção de espaços.
texto = "  Python  "
texto.strip()   # remove espaços do início e fim
texto.lstrip()  # remove espaços da esquerda
texto.rstrip()  # remove espaços da direita

# Substituição de caracteres ou palavras.
texto = "Python é legal"
texto.replace("legal", "incrível")
# 'Python é incrível'

texto = "Python é legal"

texto.replace("legal", "incrível") # 'Python é incrível'

# Quebrar strings (split)
texto = "dados,python,analise"
texto.split(",") # ['dados', 'python', 'analise']

# Unir strings (join)
lista = ["Python", "para", "dados"]
" ".join(lista) # 'Python para dados'

# Verificação de conteúdo
texto = "123"
texto.isnumeric()   # True
texto.isalpha()     # False
texto.isalnum()     # True
texto.islower()     # True
texto.isupper()     # False

# Busca dentro da string
texto = "Análise de dados com Python"
texto.find("dados") # retorna a posição (8)
texto.startswith("Ana") # True
texto.endswith("thon")  # True

# find() retorna -1 se não encontrar in também é muito usado:
"dados" in texto  # True

# Contagem de caracteres ou palavras
texto = "banana"
texto.count("a")  # 3
len(texto)        # 6

# Fatiamento (slicing)
texto = "Python"
texto[0]     # 'P'
texto[0:3]   # 'Pyt'
texto[-1]    # 'n'
texto[::-1]  # 'nohtyP' (inverte a string)

# Formatação de strings
# f-strings (recomendado)
nome = "Marcela"
idade = 30
f"Meu nome é {nome} e tenho {idade} anos"
format("Meu nome é {} e tenho {} anos".format(nome, idade))

# Limpeza de texto (muito usada em dados)
texto = "  Olá, Mundo!  "
texto.strip().lower().replace(",", "")
# 'olá mundo!'

# Em Python existem várias funções (métodos) para manipular strings.

# Exemplos:

# =====================================================================================
# Função len() - Retorna a quantidade de caracteres da string
# =====================================================================================

texto_len = "Python"
print("len():", len(texto_len))  # Resultado = 6

texto_len = "Aprendendo Python"
print("len():",len(texto_len)) # Resultado = 17.

# =====================================================================================
# Métodos de capitalização - Funções capitalize() e title()
# capitalize() - deixa apenas o primeiro caractere da string em maiúsculo
# title() - deixa a primeira letra de cada palavra em maiúsculo
# =====================================================================================

texto_caps = "análise de dados"
print("capitalize():", texto_caps.capitalize()) # Resultado Análise de dados
print("title():", texto_caps.title()) # Resultado: Análise De Dados.

# =====================================================================================
# Métodos de contagem - Função count()
# count() - conta quantas vezes um caractere aparece na string
# =====================================================================================

texto_count = "Marcela"
print("count():", texto_count.count("a"))  # Resultado =  2 as.

texto_count = "Marcela Morais"
print("count():",texto_count.count("a")) # Resultado =  3 as.

# =====================================================================================
# Métodos de verificação de início e fim - Funções startswith() e endswith()
# startswith() - verifica se a string começa com o valor informado
# endswith() - verifica se a string termina com o valor informado
# =====================================================================================

texto_verifica = "python.py"
print("startswith():", texto_verifica.startswith("py"))  # True
print("endswith():", texto_verifica.endswith(".py"))  # True

string = "Marcela"
print(string.startswith("Ma")) # Resultado = True.

string = "Marcela"
print(string.endswith("Ma")) # Resultado = False.

# =====================================================================================
# Métodos de verificação de conteúdo
# isalnum() - verifica se a string possui apenas letras e números
# isalpha() - verifica se a string possui apenas letras
# islower() - verifica se todos os caracteres alfabéticos estão em minúsculo
# isupper() - verifica se todos os caracteres alfabéticos estão em maiúsculo
# # =====================================================================================


texto1 = "Python123"
texto2 = "Python"
texto3 = "python"
texto4 = "PYTHON"
print("isalnum():", texto1.isalnum())  # True
print("isalpha():", texto2.isalpha())  # True
print("islower():", texto3.islower())  # True
print("isupper():", texto4.isupper())  # True

# =====================================================================================
# Métodos de transformação de texto
# lower() - converte todos os caracteres para minúsculo
# upper() - converte todos os caracteres para maiúsculo
# swapcase() - inverte letras maiúsculas para minúsculas e vice-versa
# =====================================================================================

texto_transform = "Python Para Dados"
print("lower():", texto_transform.lower())
print("upper():", texto_transform.upper())
print("swapcase():", texto_transform.swapcase())

# =====================================================================================
# Métodos de divisão e substituição
# split() - divide a string em uma lista, usando o separador informado
# replace() - substitui parte da string por outro texto
# =====================================================================================

texto_split = "python,analise,dados"
print("split():", texto_split.split(","))

texto_replace = "Python é legal"
print("replace():", texto_replace.replace("legal", "incrível"))

# =====================================================================================
# Métodos de busca
# find() - retorna a posição inicial do texto procurado ou -1 se não encontrar
# =====================================================================================

texto_find = "Análise de dados com Python"
print("find():", texto_find.find("dados"))

# =====================================================================================
# Métodos de alinhamento de texto
# ljust() - alinha o texto à esquerda preenchendo com espaços ou caracteres definidos
# rjust() - alinha o texto à direita preenchendo com espaços ou caracteres definidos
# center() - centraliza o texto preenchendo com espaços ou caracteres definidos
# =====================================================================================

palavra = "Python"
print("ljust():", palavra.ljust(10, "-"))
print("rjust():", palavra.rjust(10, "-"))
print("center():", palavra.center(10, "-"))

# =====================================================================================
# Métodos de remoção de espaços
# lstrip() - remove espaços em branco do início da string
# rstrip() - remove espaços em branco do final da string
# strip() - remove espaços em branco do início e do final da string
# =====================================================================================

texto_espacos = "   Python   "
print("lstrip():", texto_espacos.lstrip())
print("rstrip():", texto_espacos.rstrip())
print("strip():", texto_espacos.strip())

# =====================================================================================


