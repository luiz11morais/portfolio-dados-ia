# Projeto 2 — Dashboard de vendas em Excel (Olist)

Painel em Excel com os indicadores de vendas do e-commerce
brasileiro, a partir da mesma base pública da Olist e dos
mesmos critérios do Projeto 1 (só pedidos entregues;
receita = soma dos itens).

## O que o arquivo tem

`dashboard_vendas_olist.xlsx` — 4 abas:

- **Dashboard**: KPIs (96.470 pedidos, R$ 13.220.248,93 de
  receita, ticket médio de R$ 137,04, entrega média de
  12,6 dias, 8,1% após a data estimada), receita mensal,
  top 10 categorias e top 10 estados, com 2 gráficos.
- **Receita mensal**: 24 meses (set/2016 a ago/2018),
  receita e nº de pedidos por mês.
- **Por categoria**: top 10 categorias por receita
  (beleza_saude em 1º, R$ 1.233.131,72).
- **Por estado**: top 10 estados por receita
  (SP em 1º, R$ 5.066.562,98).

Os números batem com o Projeto 1 — o script tem uma
checagem (`assert`) que só gera o arquivo se os totais
conferirem.

## Como gerar de novo

```bash
pip install -r requirements.txt
python gerar_dashboard.py
```

O script lê os CSVs já baixados em
`../projeto-1-analise-vendas-olist/data/` — não baixa
nada de novo.

## Para o Power BI

As abas **Receita mensal**, **Por categoria** e **Por estado**
são tabelas limpas, prontas para importar no Power BI
(Obter Dados → Excel) e remontar o mesmo painel lá.
