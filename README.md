# 🗺️ RPA Google Maps Visual

## 📖 Descrição do Projeto

O **RPA Google Maps Visual** é uma automação desenvolvida em **Python + Selenium** que realiza buscas no **Google Maps**, coleta dados de estabelecimentos (como nome, endereço, nota, quantidade de avaliações, telefone e site) e exporta tudo automaticamente para planilhas **Excel (.xlsx)**.

O sistema foi projetado para executar **diariamente às 13h**, de forma automática, buscando diferentes categorias de locais — como **Academias** e **Restaurantes** — em cidades configuradas pelo usuário.

---

## ⚙️ Funcionalidades

- 🔍 Busca automática de locais no Google Maps  
- 📍 Captura de dados:  
  - Nome  
  - Nota  
  - Avaliações  
  - Endereço  
  - Telefone   
  - Site  
- 💾 Exporta resultados para planilhas Excel organizadas por categoria e cidade  
- 🕐 Agendamento automático para rodar **todos os dias às 13h**  
- 🧠 Tratamento de exceções para lidar com elementos ausentes no Maps  
- 💻 Log completo das execuções  

---

## 🧩 Estrutura do Projeto

```

rpa_googlemaps_visual/
│
├─ src/
│ ├─ main.py # Script principal com a execução da automação e agendamento diário
│ ├─ scheduler_runner.py # Responsável pelo agendamento (executa diariamente às 13h)
│ ├─ config_loader.py # Carrega as configurações e parâmetros das buscas
│ ├─ maps_scraper.py # Classe principal de raspagem (Selenium + Google Maps)
│ ├─ excel_writer.py # Responsável por salvar os dados em planilhas Excel
│ ├─ utils.py # Funções auxiliares (tratamento de dados, paths, etc.)
│ └─ logger_setup.py # Configuração centralizada de logs
│
├─ resultados/ # Saída das planilhas geradas (.xlsx)
│
├─ requirements.txt # Dependências do projeto
├─ README.md # Documentação do projeto
└─ .venv/ # Ambiente virtual Python (local)

````

---

## 🧱 Tecnologias Utilizadas

- **Python 3.10+**
- **Selenium**
- **Pandas**
- **OpenPyXL**
- **Schedule**
- **Chrome WebDriver (via webdriver_manager)**

---

## 🚀 Instalação e Execução

### 1️⃣ Clone o repositório

```bash
git clone https://github.com/guto905/rpa_googlemaps_visual.git
cd rpa_googlemaps_visual
````

### 2️⃣ Crie e ative o ambiente virtual

```bash
python -m venv .venv
.\.venv\Scripts\activate   # Windows
```

### 3️⃣ Instale as dependências

```bash
pip install -r requirements.txt
```

### 4️⃣ Execute manualmente (sem agendamento)

```bash
python -m src.main
```

### 5️⃣ Execução automática diária

O script está configurado para rodar **automaticamente todos os dias às 13:00**.
Se quiser manter rodando em background, basta deixar o processo ativo (ou configurar via agendador de tarefas do Windows / cron no Linux).

---

## 🧾 Saída

Os arquivos são salvos automaticamente dentro da pasta:

```
/resultados
```

Com nomes no formato:

```
academias_ribeirao_preto_sp.xlsx
restaurantes_sao_paulo_sp.xlsx
```

---

## 🧑‍💻 Exemplo de Uso

| Nome                     | Nota | Avaliações | Endereço               | Telefone       | Site                                                  |
| ------------------------ | ---- | ---------- | ---------------------- | -------------- | ----------------------------------------------------- |
| Academia Alpha           | 4.7  | 125        | Av. Independência, 300 |                |                                                       |
| Restaurante Sabor & Arte | 4.5  | 520        | R. das Flores, 21      |                | [www.saborearte.com.br](http://www.saborearte.com.br) |

---

## 🧩 Possíveis Melhorias Futuras

* Suporte a múltiplas categorias configuráveis via arquivo JSON
* Integração com Google Sheets ou banco de dados
* Envio automático por e-mail com relatório diário
* Dashboard de acompanhamento (Streamlit ou Flask)

---

## 👨‍💻 Autor

**Gustavo de Mouraria Pereira**
💼 Desenvolvedor RPA e automações Python
🔗 [GitHub](https://github.com/guto905)

---

## 🛠️ Licença

Este projeto é distribuído sob a licença **MIT**.
Sinta-se livre para usar e modificar.

```

---



