# RPA - Busca de Estabelecimentos (Google Maps)
Projeto para o desafio técnico — busca de estabelecimentos no Google Maps e exportação para Excel.

## Resumo
Robô em Python que:
- Lê um arquivo `config.json` com várias buscas (tipo, cidade, quantidade).
- Executa buscas no Google Maps (Selenium).
- Coleta: Nome, Nota, Quantidade de Avaliações, Endereço, Telefone, Link.
- Salva os resultados em um arquivo `.xlsx` com uma aba por busca.
- Suporta execução manual e agendada (APScheduler) e execução em Docker.

> Observação: O scraping depende de seletores do Google Maps que podem mudar. Em produção, recomenda-se o uso da **Google Places API**.

## Estrutura
See repository files. Follow instructions to run.
