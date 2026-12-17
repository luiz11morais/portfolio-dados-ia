# Portfólio — Luiz Henrique

Moro em Aparecida de Goiânia (GO) e estou em transição para dados e IA.
Ensino médio completo. Certificados: Google AI Professional Certificate
(Coursera, 2026) e IA para Todos (StartSe / Movimento IA Brasil, 2026).
Busco a primeira oportunidade na área — júnior ou estágio, em
Goiânia e região metropolitana ou remoto.

**Contato:** luiz11morais@gmail.com

**Em uso nos projetos de estudo:** Python, pandas, matplotlib, Excel e SQL (SQLite).
**Objetivo de aprendizado:** Power BI, LLMs e APIs.

> Honestidade do portfólio: não há experiência profissional em
> dados/IA aqui — os projetos abaixo são de estudo, com bases
> reais e públicas, feitos para mostrar o que já sei fazer.

## Projetos

### 1. Análise de vendas do e-commerce brasileiro — ✅ pronto
Python, pandas e matplotlib sobre a base real da Olist
(96.470 pedidos entregues, 2016–2018).
Receita total de R$ 13,2 mi, ticket médio de R$ 137,04,
tempo médio de entrega de 12,6 dias e 8,1% de entregas após
a data estimada. Gráficos e resumo gerados pelo script.

→ `projeto-1-analise-vendas-olist/` — rode com
`pip install -r requirements.txt` e `python analise_vendas.py`

### 2. Dashboard de vendas em Excel / Power BI — ✅ pronto
Painel em Excel com indicadores por mês, categoria e estado
a partir da mesma base da Olist, com os mesmos números do
Projeto 1 (R$ 13,2 mi, ticket de R$ 137,04). Abas de dados
prontas para importar no Power BI. Mostra visualização e
indicadores — o que a Avex valoriza.

→ `projeto-2-dashboard-excel/` — rode com
`pip install -r requirements.txt` e `python gerar_dashboard.py`

### 3. Automação com IA generativa — ✅ pronto
Assistente em Python que responde perguntas em português sobre as
vendas da Olist, com os mesmos números dos Projetos 1 e 2.
Responde receita total, ticket médio, entrega/atraso, top
categorias e estados, e a receita de uma categoria, estado ou
mês específico. Tem modo LLM opcional (via `OPENAI_API_KEY`):
o LLM só reescreve a resposta, usando somente os números
calculados — sem a chave, funciona com respostas em modelo.

→ `projeto-3-automacao-ia/` — rode com
`pip install -r requirements.txt` e
`python assistente_vendas.py --exemplos`

### 4. A mesma análise Olist em SQL — ✅ pronto
Cinco consultas em SQL (SQLite) sobre a mesma base: KPIs, receita
mensal, top 10 categorias, top 10 estados e atraso por estado
(`HAVING` com mínimo de 500 pedidos). Os números batem com os
Projetos 1 e 2: 96.470 pedidos, R$ 13.220.248,93 de receita e
ticket médio de R$ 137,04. Novidade: entre estados com 500+
pedidos, o MA tem a maior taxa de entrega após a data estimada
(19,7%, média de 21,6 dias).

→ `projeto-4-sql-olist/` — consultas `.sql` e `resultados.md`

## Como publicar no GitHub (quando quiser)
1. Criar um repositório novo no GitHub (ex.: `portfolio-dados`).
2. Nesta pasta, rodar:
   ```bash
   git init
   git add .
   git commit -m "Portfólio de dados e IA — 4 projetos Olist"
   git branch -M main
   git remote add origin https://github.com/SEU-USUARIO/portfolio-dados.git
   git push -u origin main
   ```
   A pasta `data/` (CSV da Olist, ~42 MB) já está no `.gitignore`
   e não será enviada — quem clonar roda o script e baixa a base.
3. Colar o link do repositório no currículo e na candidatura da Avex.

## Vaga-alvo
Cientista de Dados Júnior | Data & AI — Avex AI, Goiânia.
A vaga avalia projetos pessoais/acadêmicos; Python e SQL são
o essencial e conhecimento em LLMs é desejável, não obrigatório.
