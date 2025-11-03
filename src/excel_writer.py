import logging
import pandas as pd
from pathlib import Path

logger = logging.getLogger("rpa_gmaps.excel_writer")

def save_results(data: pd.DataFrame, output_path: str):
    """Salva os resultados em um arquivo Excel."""
    try:
        if data is None or data.empty:
            logger.warning("⚠️ Nenhum dado coletado — Excel não será criado.")
            return

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        data.to_excel(output_path, index=False, engine="openpyxl")
        logger.info(f"✅ Resultados salvos com sucesso em: {output_path}")

    except Exception as e:
        logger.exception(f"Erro ao salvar resultados em Excel: {e}")
