# Projeto 4 — A mesma análise Olist, agora em SQL

Projeto de estudo em transição para dados/IA. Repete em SQL (SQLite)
a análise do Projeto 1 (Python/pandas), sobre a mesma base pública
da Olist, para praticar a ferramenta que as vagas júnior mais pedem
— por exemplo, a vaga de Cientista de Dados Júnior da Avex AI lista
SQL e Python como conhecimentos essenciais.

## Consultas
- `01_kpis.sql` — pedidos, receita, ticket médio, entrega média e % após a data estimada (CTE + agregações)
- `02_receita_mensal.sql` — receita por mês (`strftime` + `GROUP BY`)
- `03_top_categorias.sql` — top 10 categorias (`JOIN` itens → produtos)
- `04_top_estados.sql` — top 10 estados (`JOIN` pedidos → clientes)
- `05_atraso_por_estado.sql` — estados com mais atraso (`HAVING` com mínimo de 500 pedidos)

Resultados completos em `resultados.md`. Os números batem com os
Projetos 1 e 2: 96.470 pedidos entregues, R$ 13.220.248,93 de
receita, ticket médio R$ 137,04, entrega média 12,6 dias e 8,1%
após a data estimada. Categoria líder: beleza_saude
(R$ 1.233.131,72). Estado líder: SP (R$ 5.066.562,98).
Novidade desta versão: entre estados com 500+ pedidos, o MA tem a
maior taxa de entrega após a estimada (19,7%, média de 21,6 dias),
seguido de CE (15,3%) e BA (14,0%).

## Como praticar (30 min, para conseguir explicar numa entrevista)
1. Rode `01_kpis.sql` e explique em voz alta o que a CTE `entregues` filtra e por quê.
2. Mude o `LIMIT 10` de `03` para 5 e confira se o 1º lugar continua beleza_saude.
3. Em `05`, troque o mínimo de 500 para 100 e veja se algum estado pequeno entra no topo — é o motivo do `HAVING`.
4. Pergunta de entrevista provável: "qual a diferença entre `WHERE` e `HAVING`?" — `WHERE` filtra linhas antes de agrupar; `HAVING` filtra os grupos depois do `GROUP BY` (é o que a consulta 05 usa).

## Honestidade
É projeto de estudo, não experiência profissional em SQL. No
currículo/candidatura, entra como "projeto de estudo em SQL
(SQLite) sobre base pública", sem afirmar domínio da ferramenta.
