# Projeto 3 — Automação com IA generativa: assistente de vendas (Olist)

Assistente em Python que responde perguntas em português sobre as
vendas do e-commerce brasileiro, a partir da mesma base pública da
Olist e dos mesmos números dos Projetos 1 e 2 (96.470 pedidos
entregues, R$ 13.220.248,93 de receita, ticket médio R$ 137,04).

## O que ele faz

- Agrega a base com pandas (receita total, por mês, por categoria
  e por estado, ticket médio, tempo de entrega e taxa de atraso).
- Responde perguntas como "Qual foi a receita total?", "Qual é o
  ticket médio?", "Quanto faturou beleza_saude?" ou "Qual foi a
  receita em junho de 2017?" — sempre com os números calculados
  da base, sem inventar nada. O script tem uma checagem (`assert`)
  que só continua se os totais baterem com os Projetos 1 e 2.
- **Modo LLM (opcional):** se a variável `OPENAI_API_KEY` estiver
  definida, a resposta base é reescrita por um LLM, usando somente
  os números calculados como contexto. Sem a chave, o assistente
  funciona normalmente com as respostas em modelo — é assim que
  ele foi testado aqui, sem nenhuma chave.

## Como rodar

```bash
pip install -r requirements.txt
python assistente_vendas.py --pergunta "Qual foi a receita total?"
python assistente_vendas.py --exemplos   # roda 8 perguntas e salva respostas_exemplo.md
python assistente_vendas.py              # modo interativo
```

Com LLM (opcional):

```bash
export OPENAI_API_KEY="sua-chave"
python assistente_vendas.py --pergunta "Qual foi a receita total?"
```

## Arquivos

- `assistente_vendas.py` — o assistente (agregação + respostas + modo LLM)
- `respostas_exemplo.md` — 8 perguntas e respostas geradas pelo script
- `requirements.txt` — pandas (a chamada ao LLM usa só a biblioteca padrão)

## O que aprendi / o que dá para melhorar

- Automatizar uma pergunta-resposta sobre dados: agregar uma vez,
  responder muitas vezes, sem recalcular tudo a cada pergunta.
- Separar fato de texto: os números vêm do cálculo; o LLM só
  reescreve, não cria números — isso evita alucinação.
- Próximo passo: ligar o assistente a um banco SQL em vez de CSVs,
  e registrar as perguntas mais feitas.
