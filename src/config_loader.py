from pathlib import Path
from typing import List
from pydantic import BaseModel, validator
import json

class SearchEntry(BaseModel):
    tipo_estabelecimento: str
    cidade: str
    quantidade: int

    @validator("quantidade")
    def positive_qty(cls, v):
        if v <= 0:
            raise ValueError("quantidade deve ser > 0")
        return v

def load_config(path: str = "config.json") -> List[SearchEntry]:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Arquivo de configuração não encontrado: {path}")
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("Config JSON deve ser uma lista de objetos")
    entries = []
    for item in data:
        entries.append(SearchEntry(**item))
    return entries
