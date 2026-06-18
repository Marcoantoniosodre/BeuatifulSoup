#Autor: Marco Antonio
#Projeto: Raspagem de dados com BeautifulSoup

from ast import While

from bs4 import BeautifulSoup
import requests

#Abrir o arquivo HTML
with open('index.html', 'r', encoding='utf-8') as file:
    conteudo = file.read()

site = BeautifulSoup(conteudo, 'html.parser')

produtos = site.find_all('div', class_='card')

for card in produtos:
    nome = card.find('div', class_='nome').text.strip()
    preco = card.find('div', class_='preco').text.strip()

    if 'notebook' in nome.lower():
        preco = card.find('div', class_='preco').text.strip()
        print(f"{nome} | Preço: {preco}")
    else:
        print(nome)