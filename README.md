# Análise de Dados Públicos — Viagens de Servidores (ETL)

Projeto de ETL em Python (Pandas) sobre a base aberta de viagens de servidores públicos do Governo
Federal (2025), obtida no Portal da Transparência. O pipeline trata o encoding do arquivo, padroniza
os nomes de órgãos e prepara os dados para análise exploratória, demonstrando o trabalho de limpeza e
estruturação sobre uma fonte de dados real e volumosa.

> **Fonte de dados:** este projeto usa dados públicos oficiais do Portal da Transparência. Baixe o CSV
> na fonte e ajuste o caminho no script — nenhum dado sigiloso ou de terceiros está envolvido.

---

## Visão Geral

Dados abertos raramente vêm prontos: encoding legado, separadores fora do padrão e categorias
inconsistentes são a regra. O projeto mostra como transformar o CSV bruto de viagens de servidores em
uma base limpa e padronizada, pronta para análise — o tipo de tratamento que antecede qualquer
dashboard ou modelo.

## Contexto e Objetivo

A base de viagens de servidores é um caso realista de dado público: grande, com codificação
Windows-1252 e nomenclatura de órgãos heterogênea. O objetivo é exercitar, de ponta a ponta, a etapa
de ETL que mais consome tempo em projetos reais — leitura correta, padronização e preparação — usando
uma fonte que qualquer pessoa pode auditar.

## O que o Projeto Demonstra

- Leitura robusta de CSV com encoding `Windows-1252` e separador `;`.
- Padronização de categorias (ex.: normalização de nomes de órgãos).
- Preparação da base para análise exploratória.

## Stack

Python - Pandas - ETL - Dados Abertos - Análise Exploratória.

## Como Rodar

```bash
pip install pandas
# baixe o CSV no Portal da Transparência e ajuste o caminho no script
python viagens_publicas_2025.py
```

## Estrutura do Projeto

```text
viagens_publicas_2025.py   -> ETL: leitura, tratamento de encoding e padronização
```

## Autor

José Vitor Santos Pinheiro — Análise de Dados e Inteligência Comercial (Varejo, Indústria e Distribuição).
Contato: vytorsantt@gmail.com
