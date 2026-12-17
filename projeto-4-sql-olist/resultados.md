# Projeto 4 — Resultados das consultas SQL

Base Olist, mesmo filtro do Projeto 1 (pedidos entregues). Gerado rodando as consultas `.sql` desta pasta em SQLite sobre os CSVs do Projeto 1.

## 01_kpis.sql

| pedidos_entregues | receita_total | ticket_medio | entrega_media_dias | pct_apos_estimada |
| --- | --- | --- | --- | --- |
| 96470 | 13220248.93 | 137.04 | 12.6 | 8.1 |

## 02_receita_mensal.sql

| mes | pedidos | receita |
| --- | --- | --- |
| 2016-09 | 1 | 134.97 |
| 2016-10 | 265 | 40325.11 |
| 2016-12 | 1 | 10.9 |
| 2017-01 | 750 | 111798.36 |
| 2017-02 | 1653 | 234223.4 |
| 2017-03 | 2546 | 359198.85 |
| 2017-04 | 2303 | 340669.68 |
| 2017-05 | 3545 | 489159.25 |
| 2017-06 | 3135 | 421923.37 |
| 2017-07 | 3872 | 481604.52 |
| 2017-08 | 4193 | 554699.7 |
| 2017-09 | 4150 | 607399.67 |
| 2017-10 | 4478 | 648247.65 |
| 2017-11 | 7288 | 987648.07 |
| 2017-12 | 5513 | 726033.19 |
| 2018-01 | 7069 | 924645.0 |
| 2018-02 | 6555 | 826437.13 |
| 2018-03 | 7003 | 953356.25 |
| 2018-04 | 6798 | 973534.09 |
| 2018-05 | 6749 | 977544.69 |
| 2018-06 | 6096 | 855591.97 |
| 2018-07 | 6156 | 867486.47 |
| 2018-08 | 6351 | 838576.64 |

## 03_top_categorias.sql

| categoria | itens | receita |
| --- | --- | --- |
| beleza_saude | 9465 | 1233131.72 |
| relogios_presentes | 5857 | 1165898.98 |
| cama_mesa_banho | 10953 | 1023434.76 |
| esporte_lazer | 8430 | 954673.55 |
| informatica_acessorios | 7643 | 888613.62 |
| moveis_decoracao | 8160 | 711927.69 |
| utilidades_domesticas | 6795 | 615628.69 |
| cool_stuff | 3718 | 610204.1 |
| automotivo | 4139 | 578849.35 |
| brinquedos | 4029 | 471097.49 |

## 04_top_estados.sql

| estado | pedidos | receita |
| --- | --- | --- |
| SP | 40494 | 5066562.98 |
| RJ | 12350 | 1759651.13 |
| MG | 11354 | 1552481.83 |
| RS | 5344 | 728718.47 |
| PR | 4923 | 666063.51 |
| SC | 3546 | 507012.13 |
| BA | 3256 | 493584.14 |
| DF | 2080 | 296498.41 |
| GO | 1957 | 282836.7 |
| ES | 1995 | 268643.45 |

## 05_atraso_por_estado.sql

| estado | pedidos | entrega_media_dias | pct_apos_estimada |
| --- | --- | --- | --- |
| MA | 717 | 21.6 | 19.7 |
| CE | 1279 | 21.3 | 15.3 |
| BA | 3256 | 19.3 | 14.0 |
| RJ | 12350 | 15.3 | 13.5 |
| PA | 946 | 23.8 | 12.4 |
| ES | 1995 | 15.8 | 12.2 |
| MS | 701 | 15.6 | 11.6 |
| PB | 517 | 20.4 | 11.0 |
| PE | 1593 | 18.4 | 10.8 |
| SC | 3546 | 15.0 | 9.8 |
