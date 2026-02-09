"""
========================================================
GUIA COMPLETO — BIBLIOTECAS EM PYTHON (INICIANTES)
========================================================

📌 O que é uma biblioteca?
Uma biblioteca em Python é um conjunto de códigos prontos
(funções, classes e módulos) que podemos reutilizar.

Vantagens:
- Evita recriar soluções
- Acelera o desenvolvimento
- Código mais limpo e confiável
========================================================
"""

# ======================================================
# 1️⃣ FORMAS DE IMPORTAR BIBLIOTECAS
# ======================================================

# Importa a biblioteca inteira
import math

# Importa funções específicas
from math import sqrt, pow

# Importa com apelido (alias)
import math as m

print("Importações funcionando ✔")


# ======================================================
# 2️⃣ BIBLIOTECA math (PADRÃO)
# Cálculos matemáticos
# ======================================================

print("\n🔹 Biblioteca math")

print("Raiz quadrada de 25:", math.sqrt(25))
print("2 elevado a 3:", math.pow(2, 3))
print("Raiz quadrada de 16:", sqrt(16))
print("PI:", m.pi)
print("Arredondar para cima:", math.ceil(4.2))
print("Arredondar para baixo:", math.floor(4.8))


# ======================================================
# 3️⃣ BIBLIOTECA time (PADRÃO)
# Trabalhar com tempo
# ======================================================

import time

print("\n🔹 Biblioteca time")
print("Aguardando 2 segundos...")
time.sleep(2)
print("Continuando execução")

print("Timestamp atual:", time.time())


# ======================================================
# 4️⃣ BIBLIOTECA tkinter (PADRÃO)
# Interface gráfica (GUI)
# ======================================================

"""
⚠️ Para testar a janela, execute este arquivo no VS Code
e NÃO comente o mainloop().
"""

import tkinter as tk

janela = tk.Tk()
janela.title("Exemplo Tkinter")
janela.geometry("300x150")

label = tk.Label(janela, text="Olá, Tkinter!")
label.pack(pady=10)

botao = tk.Button(janela, text="Fechar", command=janela.destroy)
botao.pack()

# Descomente para ver a janela
# janela.mainloop()


# ======================================================
# 5️⃣ BIBLIOTECA smtplib (PADRÃO)
# Envio de e-mails
# ======================================================

import smtplib

"""
⚠️ Exemplo educacional.
Não execute sem configurar e-mail e senha.
"""

# servidor = smtplib.SMTP("smtp.gmail.com", 587)
# servidor.starttls()
# servidor.login("email@gmail.com", "senha")
# servidor.sendmail(
#     "email@gmail.com",
#     "destino@gmail.com",
#     "Assunto: Teste\n\nMensagem de teste"
# )
# servidor.quit()

print("\n🔹 smtplib: estrutura básica para envio de e-mails")


# ======================================================
# 6️⃣ BIBLIOTECA urllib (PADRÃO)
# Trabalhar com URLs
# ======================================================

from urllib.request import urlopen

print("\n🔹 Biblioteca urllib")

# Exemplo simples (pode falhar sem internet)
# resposta = urlopen("https://www.example.com")
# print(resposta.read())


# ======================================================
# 7️⃣ BIBLIOTECAS EXTERNAS
# Precisam ser instaladas com pip
# ======================================================

"""
Instalação no terminal:

pip install numpy
pip install pillow
"""


# ======================================================
# 8️⃣ BIBLIOTECA numpy (EXTERNA)
# Cálculo numérico e análise de dados
# ======================================================

import numpy as np

print("\n🔹 Biblioteca numpy")

numeros = np.array([10, 20, 30, 40, 50])

print("Array:", numeros)
print("Soma:", np.sum(numeros))
print("Média:", np.mean(numeros))
print("Máximo:", np.max(numeros))
print("Mínimo:", np.min(numeros))


# ======================================================
# 9️⃣ BIBLIOTECA Pillow / PIL (EXTERNA)
# Manipulação de imagens
# ======================================================

from PIL import Image

"""
Exemplo de uso (substitua por uma imagem válida):

imagem = Image.open("foto.jpg")
imagem.show()
"""

print("\n🔹 Pillow: manipulação de imagens")


# ======================================================
# 🔟 RESUMO FINAL
# ======================================================

"""
✔ Bibliotecas padrão já vêm com o Python
✔ Bibliotecas externas precisam de pip
✔ Podemos importar:
   - tudo
   - funções específicas
   - com apelidos (alias)

Python é poderoso por causa das bibliotecas ❤️
"""
