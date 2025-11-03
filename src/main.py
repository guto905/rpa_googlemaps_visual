import logging
import schedule
import time
from src.maps_scraper import GoogleMapsScraper
from src.utils import save_to_excel

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def run_from_config():
    logging.info("Iniciando automação do Google Maps...")

    scraper = GoogleMapsScraper(
        delay_click=9,
        delay_scroll=3
    )

    tasks = [
        ("Academias", "Ribeirão Preto, SP", 15),
        ("Restaurantes", "São Paulo, SP", 10)
    ]

    try:
        for categoria, cidade, limite in tasks:
            logging.info(f"Processando: {categoria} - {cidade}")
            dados = scraper.search_places(f"{categoria} em {cidade}", limite)

            if dados:
                filename = f"resultados/{categoria.lower()}_{cidade.lower().replace(',', '').replace(' ', '_')}.xlsx"
                save_to_excel(dados, filename)
                logging.info(f"📄 Arquivo salvo: {filename}")
            else:
                logging.warning(f"Nenhum resultado capturado para {categoria} - {cidade}")

        logging.info("✅ Automação concluída com sucesso!")

    except Exception as e:
        logging.error(f"Erro durante a execução principal: {e}")

    finally:
        scraper.close()
        logging.info("🧹 WebDriver encerrado com sucesso")

# 🕐 Agendamento diário às 13:00
schedule.every().day.at("13:00").do(run_from_config)
logging.info("⏰ Agendamento configurado: o script rodará automaticamente todos os dias às 13:00.")

if __name__ == "__main__":
    while True:
        schedule.run_pending()
        time.sleep(60)
