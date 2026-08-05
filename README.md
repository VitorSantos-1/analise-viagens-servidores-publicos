# ✈️ Análise de Dados Públicos — Viagens de Servidores (ETL)

**Projeto pessoal** com **dados abertos do governo brasileiro**: um ETL em Python (Pandas) sobre a base de
**viagens de servidores públicos (2025)**, tratando encoding, padronizando nomes de órgãos e preparando os dados
para análise exploratória.

> ℹ️ Este projeto usa **dados públicos oficiais** (Portal da Transparência). Baixe o CSV da fonte e ajuste o caminho no script.

## 🎯 O que faz
- Carrega o CSV (tratando `encoding` Windows-1252 e separador `;`).
- Padroniza órgãos (ex.: "MINISTÉRIO" → "MIN.").
- Prepara a base para análise exploratória.

## ▶️ Como rodar
```bash
pip install pandas
python viagens_publicas_2025.py
```

---

### 🧰 Competências demonstradas
`Python` · `Pandas` · `ETL` · `Dados Abertos` · `Análise Exploratória`

### 👤 Autor
**José Vitor Santos Pinheiro** — Analista de Dados / BI / Ciência de Dados · vytorsantt@gmail.com
