# Projeto 1 — Análise de vendas do e-commerce brasileiro (Olist)

Análise em Python (pandas + matplotlib) de uma base real e pública:
o Olist Brazilian E-Commerce Dataset, com pedidos de 2016 a 2018.

## O que foi feito
- Limpeza de datas e junção de 4 tabelas: pedidos, itens, produtos e clientes.
- Filtro para pedidos entregues (96.470 pedidos).
- Receita mensal, por categoria e por estado; ticket médio; tempo de entrega
  (média e mediana) e taxa de pedidos entregues após a data estimada.

## Resultados (gerados pelo script — ver `resumo.md`)
- Receita total (pedidos entregues): **R$ 13.220.248,93**
- Ticket médio: **R$ 137,04**
- Tempo médio de entrega: **12,6 dias** (mediana: 10,2 dias)
- Entregues após a data estimada: **8,1%**
- Maior categoria: **beleza_saude** (R$ 1.233.131,72)
- Maior estado: **SP** (R$ 5.066.562,98)

## Gráficos
- `graficos/receita_mensal.png` — receita por mês
- `graficos/top_categorias.png` — top 10 categorias por receita
- `graficos/tempo_entrega.png` — distribuição do tempo de entrega

## Como rodar
```bash
pip install -r requirements.txt
python analise_vendas.py
```
Na primeira execução o script baixa os CSVs da Olist para `data/`
(essa pasta está no `.gitignore` e não vai para o GitHub).
O script regera os gráficos e o `resumo.md` com os números.

## Ferramentas
Python, pandas, matplotlib. Próximo passo: repetir as mesmas
agregações em SQL e comparar os números.
