import time
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException


class GoogleMapsScraper:
    def __init__(self, delay_click=8, delay_scroll=3):
        self.delay_click = delay_click
        self.delay_scroll = delay_scroll
        self.driver = None
        self.start_driver()

    def start_driver(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        logging.info("✅ WebDriver inicializado com sucesso.")

    def search_places(self, search_query, limit):
        driver = self.driver
        driver.get("https://www.google.com/maps")
        time.sleep(4)

        logging.info(f"Iniciando busca: {search_query}")
        search_box = driver.find_element(By.ID, "searchboxinput")
        search_box.clear()
        search_box.send_keys(search_query)
        search_box.send_keys(Keys.ENTER)
        time.sleep(10)

        results = []
        scroll_pause_time = self.delay_scroll
        previous_height = driver.execute_script("return document.querySelector('div[role=\"feed\"]').scrollHeight")

        while len(results) < limit:
            driver.execute_script("document.querySelector('div[role=\"feed\"]').scrollBy(0, 1000);")
            time.sleep(scroll_pause_time)
            new_height = driver.execute_script("return document.querySelector('div[role=\"feed\"]').scrollHeight")
            if new_height == previous_height:
                break
            previous_height = new_height

            cards = driver.find_elements(By.XPATH, '//a[contains(@href, "https://www.google.com/maps/place")]')
            results = list(dict.fromkeys(cards))  # remove duplicados

        logging.info(f"🔍 {len(results)} resultados encontrados.")
        data = []

        for i, card in enumerate(results[:limit], start=1):
            try:
                driver.execute_script("arguments[0].scrollIntoView(true);", card)
                time.sleep(1)
                card.click()
                time.sleep(self.delay_click)

                nome = self.safe_find_text(driver, By.XPATH, '//*[@id="QA0Szd"]/div/div/div[1]/div[3]/div/div[1]/div/div/div[2]/div[2]/div/div[1]/div[1]/h1')
                nota = self.safe_find_text(driver, By.XPATH, '//*[@id="QA0Szd"]/div/div/div[1]/div[3]/div/div[1]/div/div/div[2]/div[2]/div/div[1]/div[2]/div/div[1]/div[2]/span[1]/span[1]')
                qtd_avaliacoes = self.safe_find_text(driver, By.XPATH, '//*[@id="QA0Szd"]/div/div/div[1]/div[3]/div/div[1]/div/div/div[2]/div[2]/div/div[1]/div[2]/div/div[1]/div[2]/span[2]/span/span')

                # Verifica se é restaurante ou academia
                if "restaurante" in search_query.lower():
                    # 🧠 Endereço com fallback (restaurantes)
                    endereco = ""
                    possiveis_xpaths = [
                        '//*[@id="QA0Szd"]/div/div/div[1]/div[3]/div/div[1]/div/div/div[2]/div[9]/div[3]/button/div/div[2]/div[1]',
                        '//*[@id="QA0Szd"]/div/div/div[1]/div[3]/div/div[1]/div/div/div[2]/div[10]/div[3]/button/div/div[2]/div[1]',
                        '//*[@id="QA0Szd"]/div/div/div[1]/div[3]/div/div[1]/div/div/div[2]/div[11]/div[3]/button/div/div[2]/div[1]'
                    ]
                    for xp in possiveis_xpaths:
                        endereco = self.safe_find_text(driver, By.XPATH, xp)
                        if endereco:
                            break

                    telefone = ""  # telefone vazio
                    site = ""       # site vazio

                else:
                    # 🏋️ Para academias: tudo normal, só telefone vazio
                    endereco = self.safe_find_text(driver, By.XPATH,
                        '//*[@id="QA0Szd"]/div/div/div[1]/div[3]/div/div[1]/div/div/div[2]/div[7]/div[3]/button/div/div[2]/div[1]')
                    telefone = ""  # aqui telefone vazio
                    site = self.safe_find_attribute(driver, By.XPATH,
                        '//*[@id="QA0Szd"]/div/div/div[1]/div[3]/div/div[1]/div/div/div[2]/div[7]/div[6]/a', 'href')

                data.append({
                    "Nome": nome,
                    "Nota": nota,
                    "Avaliações": qtd_avaliacoes,
                    "Endereço": endereco,
                    "Telefone": telefone,
                    "Site": site
                })
                logging.info(f"✅ Capturado {i}: {nome}")

            except Exception as e:
                logging.warning(f"⚠️ Erro ao capturar item {i}: {e}")
                continue

        return data

    def safe_find_text(self, driver, by, value):
        try:
            return driver.find_element(by, value).text
        except NoSuchElementException:
            return ""

    def safe_find_attribute(self, driver, by, value, attribute):
        try:
            return driver.find_element(by, value).get_attribute(attribute)
        except NoSuchElementException:
            return ""

    def close(self):
        if self.driver:
            time.sleep(2)
            self.driver.quit()
            logging.info("🧹 WebDriver fechado com sucesso.")
