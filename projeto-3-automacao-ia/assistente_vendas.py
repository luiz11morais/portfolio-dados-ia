"""Projeto 3 — Automação com IA generativa: assistente de vendas (Olist).

Um assistente simples que responde perguntas em português sobre as
vendas do e-commerce brasileiro, usando os mesmos números dos
Projetos 1 e 2 (base pública da Olist, 96.470 pedidos entregues).

Como funciona:
1. O script agrega a base com pandas (receita total, por mês,
   por categoria e por estado, ticket médio e tempo de entrega).
2. Ele entende a pergunta por palavras-chave e responde SEMPRE
   com os números calculados da base — nada é inventado.
3. Modo LLM (opcional): se a variável OPENAI_API_KEY estiver
   definida, a resposta base é reescrita por um LLM, usando
   SOMENTE os números calculados como contexto. Sem a chave,
   o assistente funciona normalmente com as respostas em modelo.

Como rodar:
    pip install -r requirements.txt
    python assistente_vendas.py --pergunta "Qual foi a receita total?"
    python assistente_vendas.py --exemplos
    python assistente_vendas.py   # modo interativo (digite "sair" para encerrar)
"""
import json
import os
import re
import sys
import unicodedata
import urllib.request
from pathlib import Path

import pandas as pd

BASE = Path(__file__).parent
PROJETO1 = BASE.parent / "projeto-1-analise-vendas-olist" / "data"

MESES_PT = {
    "janeiro": "01", "fevereiro": "02", "marco": "03", "abril": "04",
    "maio": "05", "junho": "06", "julho": "07", "agosto": "08",
    "setembro": "09", "outubro": "10", "novembro": "11", "dezembro": "12",
}


def sem_acento(texto):
    return "".join(
        c for c in unicodedata.normalize("NFD", texto)
        if unicodedata.category(c) != "Mn"
    ).lower()


def brl(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def carregar_agregados():
    """Agrega a base Olist com os mesmos critérios do Projeto 1."""
    pedidos = pd.read_csv(
        PROJETO1 / "olist_orders_dataset.csv",
        parse_dates=["order_purchase_timestamp",
                     "order_delivered_customer_date",
                     "order_estimated_delivery_date"],
    )
    itens = pd.read_csv(PROJETO1 / "olist_order_items_dataset.csv")
    produtos = pd.read_csv(PROJETO1 / "olist_products_dataset.csv")
    clientes = pd.read_csv(PROJETO1 / "olist_customers_dataset.csv")

    entregues = pedidos[pedidos["order_status"] == "delivered"].copy()
    entregues = entregues.dropna(
        subset=["order_purchase_timestamp", "order_delivered_customer_date"])
    entregues["tempo_entrega_dias"] = (
        entregues["order_delivered_customer_date"]
        - entregues["order_purchase_timestamp"]
    ).dt.total_seconds() / 86400
    entregues["atrasado"] = (
        entregues["order_delivered_customer_date"]
        > entregues["order_estimated_delivery_date"]
    )
    entregues["mes"] = entregues["order_purchase_timestamp"].dt.to_period("M").astype(str)

    receita = itens.groupby("order_id")["price"].sum().rename("receita")
    df = entregues.merge(receita, on="order_id", how="left")
    df = df.merge(clientes[["customer_id", "customer_state"]],
                  on="customer_id", how="left")
    itens_entregues = itens[itens["order_id"].isin(entregues["order_id"])]
    itens_cat = itens_entregues.merge(
        produtos[["product_id", "product_category_name"]],
        on="product_id", how="left")

    por_pedido = df.drop_duplicates("order_id")
    return {
        "n_pedidos": len(entregues),
        "receita_total": float(por_pedido["receita"].sum()),
        "ticket_medio": float(por_pedido["receita"].sum()) / len(entregues),
        "tempo_medio": float(entregues["tempo_entrega_dias"].mean()),
        "tempo_mediano": float(entregues["tempo_entrega_dias"].median()),
        "taxa_atraso": float(entregues["atrasado"].mean() * 100),
        "mensal": por_pedido.groupby("mes")["receita"].sum().to_dict(),
        "pedidos_mensal": por_pedido.groupby("mes").size().to_dict(),
        "categoria": itens_cat.groupby("product_category_name")["price"].sum()
            .sort_values(ascending=False).to_dict(),
        "estado": por_pedido.groupby("customer_state")["receita"].sum()
            .sort_values(ascending=False).to_dict(),
    }


def responder(pergunta, dados):
    """Responde com base apenas nos agregados calculados."""
    p = sem_acento(pergunta)
    total = dados["receita_total"]

    # Mês específico: "2017-06" ou "junho de 2017".
    mes = re.search(r"(20\d\d)[-/ ](\d{1,2})", p)
    if not mes:
        for nome, num in MESES_PT.items():
            m = re.search(rf"{nome} de (20\d\d)", p)
            if m:
                mes = (m.group(1), num)
                break
    if mes:
        chave = f"{mes[0] if isinstance(mes, tuple) else mes.group(1)}-{int(mes[1] if isinstance(mes, tuple) else mes.group(2)):02d}"
        if chave in dados["mensal"]:
            valor = dados["mensal"][chave]
            n = dados["pedidos_mensal"][chave]
            return (f"Em {chave}, a receita foi de {brl(valor)}, com {n:,} pedidos "
                    f"entregues. Isso é {valor / total * 100:.1f}% da receita total "
                    f"({brl(total)}).")
        return f"Não há dados para {chave} na base (set/2016 a ago/2018)."

    # Categoria específica mencionada na pergunta.
    for cat, valor in dados["categoria"].items():
        if cat and sem_acento(cat) in p:
            return (f"A categoria {cat} faturou {brl(valor)} "
                    f"({valor / total * 100:.1f}% da receita total de {brl(total)}).")

    # Estado específico (sigla, ex.: SP, RJ).
    estado = re.search(r"\b([a-z]{2})\b", p)
    if estado:
        sigla = estado.group(1).upper()
        if sigla in dados["estado"]:
            valor = dados["estado"][sigla]
            return (f"O estado {sigla} faturou {brl(valor)} "
                    f"({valor / total * 100:.1f}% da receita total de {brl(total)}).")

    if "ticket" in p or "medio" in p:
        return (f"O ticket médio por pedido foi de {brl(dados['ticket_medio'])}, "
                f"com receita total de {brl(total)} em {dados['n_pedidos']:,} pedidos.")
    if "atras" in p or "atraso" in p:
        return (f"{dados['taxa_atraso']:.1f}% dos pedidos foram entregues após a data "
                f"estimada. O tempo médio de entrega foi de {dados['tempo_medio']:.1f} dias "
                f"(mediana: {dados['tempo_mediano']:.1f} dias).")
    if "entrega" in p or "tempo" in p or "demora" in p:
        return (f"O tempo médio de entrega foi de {dados['tempo_medio']:.1f} dias "
                f"(mediana: {dados['tempo_mediano']:.1f} dias), e "
                f"{dados['taxa_atraso']:.1f}% dos pedidos chegaram após a data estimada.")
    if "categoria" in p:
        top = list(dados["categoria"].items())[:3]
        lista = "; ".join(f"{c}: {brl(v)}" for c, v in top)
        return f"As 3 categorias com maior receita foram — {lista}."
    if "estado" in p:
        top = list(dados["estado"].items())[:3]
        lista = "; ".join(f"{e}: {brl(v)}" for e, v in top)
        return f"Os 3 estados com maior receita foram — {lista}."
    if "receita" in p or "faturou" in p or "vendeu" in p or "total" in p:
        return (f"A receita total foi de {brl(total)}, com {dados['n_pedidos']:,} "
                f"pedidos entregues e ticket médio de {brl(dados['ticket_medio'])}.")
    if "pedido" in p:
        return (f"Foram {dados['n_pedidos']:,} pedidos entregues, de set/2016 a ago/2018, "
                f"com receita total de {brl(total)}.")
    return ("Posso responder sobre: receita total, ticket médio, tempo de entrega "
            "e atraso, top categorias e estados, a receita de uma categoria ou "
            "estado específico, e a receita de um mês (ex.: 'receita em junho de 2017'). "
            "Tente, por exemplo: 'Qual foi a receita total?'")


def reescrever_com_llm(pergunta, resposta_base, dados):
    """Modo LLM opcional: reescreve a resposta base, sem inventar números.

    Só é usado se OPENAI_API_KEY estiver definida. O prompt inclui
    apenas os números já calculados; sem a chave, devolve a base.
    """
    chave = os.environ.get("OPENAI_API_KEY")
    if not chave:
        return resposta_base
    contexto = (f"Receita total: {brl(dados['receita_total'])}. "
                f"Pedidos: {dados['n_pedidos']:,}. "
                f"Ticket médio: {brl(dados['ticket_medio'])}. "
                f"Tempo médio de entrega: {dados['tempo_medio']:.1f} dias. "
                f"Atraso: {dados['taxa_atraso']:.1f}%.")
    corpo = json.dumps({
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "Você é um assistente de vendas. "
             "Reescreva a resposta em português, de forma natural e curta, "
             "usando SOMENTE os números do contexto. Não invente nenhum número."},
            {"role": "user", "content": f"Contexto: {contexto}\n"
             f"Pergunta: {pergunta}\nResposta base: {resposta_base}"},
        ],
        "temperature": 0.2,
    }).encode()
    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions", data=corpo,
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {chave}"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        texto = json.load(resp)["choices"][0]["message"]["content"].strip()
    return texto


EXEMPLOS = [
    "Qual foi a receita total?",
    "Qual é o ticket médio?",
    "Quanto tempo demora a entrega?",
    "Qual a categoria com maior receita?",
    "Qual o estado com maior receita?",
    "Qual foi a receita em junho de 2017?",
    "Quanto faturou beleza_saude?",
    "Quanto faturou SP?",
]


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--pergunta", help="Pergunta em português sobre as vendas")
    parser.add_argument("--exemplos", action="store_true",
                        help="Roda as perguntas de exemplo e salva respostas_exemplo.md")
    args = parser.parse_args()

    print("Carregando e agregando a base Olist...")
    dados = carregar_agregados()
    # Checagem: os totais têm de bater com os Projetos 1 e 2.
    assert dados["n_pedidos"] == 96470, dados["n_pedidos"]
    assert abs(dados["receita_total"] - 13220248.93) < 0.01, dados["receita_total"]
    print(f"Base pronta: {dados['n_pedidos']:,} pedidos, {brl(dados['receita_total'])}.")
    modo_llm = "ON (OPENAI_API_KEY definida)" if os.environ.get("OPENAI_API_KEY") else "OFF (sem chave — respostas em modelo)"
    print(f"Modo LLM: {modo_llm}")

    def perguntar(pergunta):
        base = responder(pergunta, dados)
        return reescrever_com_llm(pergunta, base, dados)

    if args.exemplos:
        linhas = ["# Projeto 3 — Respostas de exemplo\n",
                   "Perguntas respondidas pelo assistente a partir dos agregados "
                   "calculados da base Olist (mesmos números dos Projetos 1 e 2).\n"]
        for pergunta in EXEMPLOS:
            resposta = perguntar(pergunta)
            print(f"\nP: {pergunta}\nR: {resposta}")
            linhas.append(f"**P:** {pergunta}\n\n**R:** {resposta}\n")
        (BASE / "respostas_exemplo.md").write_text("\n".join(linhas), encoding="utf-8")
        print("\nRespostas salvas em respostas_exemplo.md")
        return

    if args.pergunta:
        print(f"\nR: {perguntar(args.pergunta)}")
        return

    print("\nDigite sua pergunta (ou 'sair' para encerrar).")
    while True:
        try:
            pergunta = input("Você: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if pergunta.lower() in ("sair", "exit", "quit"):
            break
        if pergunta:
            print(f"Assistente: {perguntar(pergunta)}")


if __name__ == "__main__":
    main()
