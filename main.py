import time
import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

URL = "https://clube.netshoes.com.br/lst/topmarcas-treino"

def iniciar_driver():
    driver = webdriver.Chrome()
    driver.get(URL)
    return driver

def rolar_pagina(driver):
    body = driver.find_element(By.TAG_NAME, "body")
    for i in range(180):
        body.send_keys(Keys.ARROW_DOWN) 

def coletar_dados(driver):
    espera = WebDriverWait(driver, 10)
    cards = espera.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "card")))
    
    produtos = []

    for card in cards:
        nome = card.find_element(By.CLASS_NAME, "card__description--name").text
        novo = card.find_element(By.CSS_SELECTOR, "span[data-price='price']").text
        
        try:
            antigo = card.find_element(By.TAG_NAME, "del").text
        except:
            antigo = "-"
        
        produtos.append([nome, antigo, novo])

    return produtos

def salvar_csv(dados):
    with open("produtos.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Nome", "Preço Antigo", "Preço Novo"])
        writer.writerows(dados)

def proxima_pagina(driver):
    try:
        espera = WebDriverWait(driver, 10)
        botao = espera.until(EC.element_to_be_clickable((By.CLASS_NAME, "pagination__next")))
        driver.execute_script("arguments[0].click();", botao)
        time.sleep(3)
        return True
    except:
        return False

def main():
    driver = iniciar_driver()
    todos_dados = []

    while True:
        rolar_pagina(driver)
        dados = coletar_dados(driver)
        todos_dados.extend(dados)

        if not proxima_pagina(driver):
            break

    salvar_csv(todos_dados)
    driver.quit()

if __name__ == "__main__":
    main()