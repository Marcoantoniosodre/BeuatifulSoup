#Autor: Marco Antonio
#Projeto: Raspagem de dados com Selenium
'''1- onde esta o item desejado?
https://www.amazon.com.br/PlayStation-Slim-Controle-Branco-Sony/dp/B0GWNFMG5L?pd_rd_w=aaz5A&content-id=amzn1.sym.c19d5325-179a-481a-afcc-71e07e754116&pf_rd_p=c19d5325-179a-481a-afcc-71e07e754116&pf_rd_r=XQCQ8S1WN2EXMFBB4MYG&pd_rd_wg=un4oW&pd_rd_r=2ca0932b-e9cc-4c76-8f75-f791b7662ade&pd_rd_i=B0GWNFMG5L&ref_=dossier_default_ref_B0GWNFMG5L
2- qual o detalhe do item?
preço, nome, descrição, etc

3- Captura a informação do item'''

#Importando as bibliotecas necessárias
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time 


driver= webdriver.Chrome(service=Service(ChromeDriverManager().install()))
url = 'https://www.amazon.com.br/Ta%C3%A7a-Mundo-Realista-Dourada-Decora%C3%A7%C3%A3o/dp/B0H31YKZTN'
time.sleep(5)

inteiro = driver.find_element(By.CLASS_NAME, 'a-price-whole').text
decimal = driver.find_element(By.CLASS_NAME, 'a-price-fraction').text

print(f'Preço: R$ {inteiro},{decimal}')

driver.quit()
