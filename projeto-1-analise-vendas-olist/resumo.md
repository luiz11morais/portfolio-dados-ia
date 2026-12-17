# Projeto 1 — Resumo dos resultados

Base: Olist Brazilian E-Commerce Dataset (dados reais e públicos).
Pedidos analisados: 96,470 entregues, de 2016-09-15 a 2018-08-29.

- Receita total (pedidos entregues): R$ 13,220,248.93
- Ticket médio por pedido: R$ 137.04
- Tempo médio de entrega: 12.6 dias (mediana: 10.2 dias)
- Pedidos entregues após a data estimada: 8.1%
- Categoria com maior receita: beleza_saude (R$ 1,233,131.72)
- Estado com maior receita: SP (R$ 5,066,562.98)

## Top 5 categorias por receita
product_category_name
beleza_saude              1233131.72
relogios_presentes        1165898.98
cama_mesa_banho           1023434.76
esporte_lazer              954673.55
informatica_acessorios     888613.62

## Top 5 estados por receita
customer_state
SP    5066562.98
RJ    1759651.13
MG    1552481.83
RS     728718.47
PR     666063.51

## O que aprendi / o que dá para melhorar
- Limpeza de datas e junção de 4 tabelas (pedidos, itens, produtos, clientes).
- Agregações em pandas: receita mensal, por categoria e por estado.
- Estatística básica: média, mediana e taxa de atraso.
- Próximo passo: repetir a análise em SQL e comparar os mesmos números.
