import pandas as pd
import os
import logging

def save_to_excel(data, filename):
    """
    Salva os dados extraídos em um arquivo Excel (.xlsx).

    Args:
        data (list): Lista de dicionários contendo os dados coletados.
        filename (str): Caminho completo onde o arquivo será salvo.
    """
    # Garante que a pasta de destino exista
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Converte os dados em DataFrame
    df = pd.DataFrame(data)

    # Salva em Excel
    df.to_excel(filename, index=False)

    logging.info(f"📄 Arquivo Excel salvo com sucesso: {filename}")
