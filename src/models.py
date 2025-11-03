from typing import Optional
from dataclasses import dataclass

@dataclass
class Establishment:
    nome: Optional[str] = None
    nota: Optional[str] = None
    quantidade_avaliacoes: Optional[str] = None
    endereco: Optional[str] = None
    telefone: Optional[str] = None
    link: Optional[str] = None

    def to_dict(self):
        return {
            "Nome": self.nome,
            "Nota": self.nota,
            "Quantidade de Avaliações": self.quantidade_avaliacoes,
            "Endereço": self.endereco,
            "Telefone": self.telefone,
            "Link": self.link
        }
