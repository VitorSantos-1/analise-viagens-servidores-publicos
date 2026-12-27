# Análise de Dados Públicos — ETL de Viagens de Servidores (2025)

Pipeline **ETL (Extract, Transform, Load)** em **Python (Pandas)** construído sobre os microdados abertos de viagens a serviço de servidores públicos do Governo Federal (**ano-base 2025**), obtidos no **Portal da Transparência**.

> **Fonte de dados:** este projeto consome exclusivamente dados públicos oficiais do Portal da Transparência. Baixe o arquivo `Viagem_2025.csv` na fonte oficial e aponte o caminho no script — nenhum dado sigiloso ou credencial está incluído aqui.

---

## Visão Geral

Dados governamentais abertos raramente chegam prontos para consumo em ferramentas de BI ou modelos analíticos: é comum encontrar codificação legada (`Windows-1252`), separador ponto e vírgula (`;`), datas armazenadas como texto, valores monetários com vírgula decimal brasileira e nomenclaturas heterogêneas para o mesmo órgão público.

O script `viagens_publicas_2025.py` documenta e executa, passo a passo, toda a esteira de **higienização, tipagem, criação de métricas financeiras e agregações analíticas** necessárias antes de qualquer dashboard executivo.

---

## Contexto de Negócio & Engenharia

Em qualquer projeto real de dados — seja em varejo privado ou em auditoria de gastos públicos —, cerca de 70% a 80% do esforço está em tornar a base confiável: garantir que datas sejam `datetime64`, que moedas virem `float64` sem perda de casas decimais e que categorias redundantes sejam normalizadas para evitar duplicidade nos agrupamentos.

## O Problema que Resolve

- **Encoding legado e separador não padrão:** leitura segura de CSV brasileiro (`encoding="Windows-1252"`, `sep=";"`) sem corromper acentuação.
- **Valores monetários incompatíveis com cálculo:** conversão automatizada de strings com vírgula decimal (`Valor diárias`, `Valor passagens`, `Valor devolução`, `Valor outros gastos`) para `float64`.
- **Nomenclatura inconsistente de órgãos:** padronização textual em caixa alta (`MINISTÉRIO` → `MIN.`, `BANCO CENTRAL DO BRASIL` → `B.C. DO BRASIL`) para consolidar corretamente os agrupamentos.
- **Falta de indicador consolidado de custo:** cálculo da coluna derivada `Despesas` somando todos os componentes financeiros da viagem, com formatação monetária (`R$`) e percentual em padrão brasileiro.

## Público e Decisões Apoiadas

- **Engenheiros e Analistas de Dados:** referência prática de ETL tabular em Pandas sobre base volumosa real.
- **Auditores & Controle Interno / Cidadãos:** leitura clara da distribuição percentual de viagens e do gasto total consolidado por órgão superior.

---

## Arquitetura do Pipeline ETL

```mermaid
flowchart LR
    E["Extração<br/>Viagem_2025.csv (Windows-1252, sep ;)"] --> T1["Padronização Textual<br/>Órgãos em caixa alta e siglas"]
    T1 --> T2["Tipagem & Conversão<br/>Datas (datetime64) e Moedas (float64)"]
    T2 --> T3["Enriquecimento<br/>Coluna Despesas = Diárias + Passagens + Devolução + Outros"]
    T3 --> L["Agregações Analíticas<br/>Volume, % Participação e Gasto Total por Órgão"]
```

---

## Transformações & Análises Implementadas (`viagens_publicas_2025.py`)

1. **Ingestão:** leitura do CSV bruto com `pd.read_csv(..., encoding="Windows-1252", sep=";")` e inspeção via `.info()`.
2. **Normalização de Entidades:** tratamento da coluna `Nome do órgão superior` com `.str.upper()` e substituições padronizadas.
3. **Conversão Temporal:** conversão segura de `Período - Data de início` e `Período - Data de fim` para `datetime64[ns]`.
4. **Saneamento Financeiro:** troca de `,` por `.` e conversão para `float` nas quatro colunas de despesas, além da criação da coluna totalizadora `Despesas`.
5. **Formatação Brasileira:** funções auxiliares `formata_moeda()` e `formata_percentual()` para apresentação executiva.
6. **Tabelas Analíticas:** cruzamento de quantidade absoluta (`value_counts()`) com participação percentual (`value_counts(normalize=True)`) e total financeiro por órgão.

---

## Stack

`Python 3` · `Pandas` · `Portal da Transparência (CSV)`

---

## Como Rodar

```bash
pip install pandas
```

1. Baixe a base de viagens de **2025** no [Portal da Transparência — Viagens a Serviço](https://portaldatransparencia.gov.br/download-de-dados/viagens).
2. Ajuste a variável `dados` no início de `viagens_publicas_2025.py` para o caminho local do `Viagem_2025.csv`.
3. Execute o pipeline:

```bash
python viagens_publicas_2025.py
```

---

## Estrutura do Projeto

```text
analise-viagens-servidores-publicos/
├── viagens_publicas_2025.py   # Script ETL completo e análises agregadas por órgão
├── .gitignore
├── LICENSE
└── README.md
```

---

## Autor

**José Vitor Santos Pinheiro** — Análise de Dados, BI & Engenharia de Dados (Varejo, Indústria e Distribuição).  
Contato: vytorsantt@gmail.com
