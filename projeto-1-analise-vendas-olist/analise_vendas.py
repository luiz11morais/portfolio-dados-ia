"""Projeto 1 — Análise de vendas do e-commerce brasileiro (Olist).

Base real e pública: Olist Brazilian E-Commerce Dataset
(https://github.com/olist/work-at-olist-data).
O script baixa os CSVs para data/ na primeira execução, limpa,
analisa e gera os gráficos em graficos/ e o resumo em resumo.md.

Como rodar:
    pip install -r requirements.txt
    python analise_vendas.py
"""
import urllib.request
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).parent
DATA = BASE / "data"
GRAFICOS = BASE / "graficos"
DATA.mkdir(exist_ok=True)
GRAFICOS.mkdir(exist_ok=True)

ARQUIVOS = {
    "olist_orders_dataset.csv": "https://raw.githubusercontent.com/olist/work-at-olist-data/master/datasets/olist_orders_dataset.csv",
    "olist_order_items_dataset.csv": "https://raw.githubusercontent.com/olist/work-at-olist-data/master/datasets/olist_order_items_dataset.csv",
    "olist_products_dataset.csv": "https://raw.githubusercontent.com/olist/work-at-olist-data/master/datasets/olist_products_dataset.csv",
    "olist_customers_dataset.csv": "https://raw.githubusercontent.com/olist/work-at-olist-data/master/datasets/olist_customers_dataset.csv",
}


def baixar():
    for nome, url in ARQUIVOS.items():
        destino = DATA / nome
        if not destino.exists():
            print(f"Baixando {nome}...")
            urllib.request.urlretrieve(url, destino)
        else:
            print(f"Já existe: {nome}")


def main():
    baixar()
    pedidos = pd.read_csv(
        DATA / "olist_orders_dataset.csv",
        parse_dates=[
            "order_purchase_timestamp",
            "order_delivered_customer_date",
            "order_estimated_delivery_date",
        ],
    )
    itens = pd.read_csv(DATA / "olist_order_items_dataset.csv")
    produtos = pd.read_csv(DATA / "olist_products_dataset.csv")
    clientes = pd.read_csv(DATA / "olist_customers_dataset.csv")

    # Limpeza: só pedidos entregues, com data de compra e de entrega.
    entregues = pedidos[pedidos["order_status"] == "delivered"].copy()
    entregues = entregues.dropna(
        subset=["order_purchase_timestamp", "order_delivered_customer_date"]
    )
    entregues["tempo_entrega_dias"] = (
        entregues["order_delivered_customer_date"]
        - entregues["order_purchase_timestamp"]
    ).dt.total_seconds() / 86400
    entregues["atrasado"] = (
        entregues["order_delivered_customer_date"]
        > entregues["order_estimated_delivery_date"]
    )
    entregues["mes"] = entregues["order_purchase_timestamp"].dt.to_period("M").astype(str)

    # Receita por pedido (soma dos itens) e junção com estado.
    receita = itens.groupby("order_id")["price"].sum().rename("receita")
    df = entregues.merge(receita, on="order_id", how="left")
    df = df.merge(clientes[["customer_id", "customer_state"]], on="customer_id", how="left")
    # Receita por categoria: itens (com preço) + produtos, só pedidos entregues.
    itens_entregues = itens[itens["order_id"].isin(entregues["order_id"])]
    itens_cat = itens_entregues.merge(
        produtos[["product_id", "product_category_name"]],
        on="product_id",
        how="left",
    )

    n_pedidos = len(entregues)
    receita_total = float(df.drop_duplicates("order_id")["receita"].sum())
    ticket_medio = receita_total / n_pedidos
    tempo_medio = float(entregues["tempo_entrega_dias"].mean())
    tempo_mediano = float(entregues["tempo_entrega_dias"].median())
    taxa_atraso = float(entregues["atrasado"].mean() * 100)

    mensal = df.drop_duplicates("order_id").groupby("mes")["receita"].sum()
    por_categoria = itens_cat.groupby("product_category_name")["price"].sum().sort_values(ascending=False)
    por_estado = (
        df.drop_duplicates("order_id").groupby("customer_state")["receita"].sum().sort_values(ascending=False)
    )

    # Gráfico 1: receita mensal.
    fig, ax = plt.subplots(figsize=(10, 4))
    mensal.plot(kind="bar", ax=ax)
    ax.set_title("Receita mensal — pedidos entregues (Olist, 2016–2018)")
    ax.set_xlabel("Mês")
    ax.set_ylabel("Receita (R$)")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(GRAFICOS / "receita_mensal.png", dpi=150)
    plt.close(fig)

    # Gráfico 2: top 10 categorias.
    fig, ax = plt.subplots(figsize=(10, 5))
    por_categoria.head(10).sort_values().plot(kind="barh", ax=ax)
    ax.set_title("Top 10 categorias por receita")
    ax.set_xlabel("Receita (R$)")
    fig.tight_layout()
    fig.savefig(GRAFICOS / "top_categorias.png", dpi=150)
    plt.close(fig)

    # Gráfico 3: tempo de entrega.
    fig, ax = plt.subplots(figsize=(8, 4))
    entregues["tempo_entrega_dias"].clip(upper=60).plot(kind="hist", bins=30, ax=ax)
    ax.set_title("Tempo de entrega (dias) — pedidos entregues")
    ax.set_xlabel("Dias")
    ax.set_ylabel("Pedidos")
    fig.tight_layout()
    fig.savefig(GRAFICOS / "tempo_entrega.png", dpi=150)
    plt.close(fig)

    top_categoria = por_categoria.index[0]
    top_estado = por_estado.index[0]
    resumo = f"""# Projeto 1 — Resumo dos resultados

Base: Olist Brazilian E-Commerce Dataset (dados reais e públicos).
Pedidos analisados: {n_pedidos:,} entregues, de {entregues['order_purchase_timestamp'].min().date()} a {entregues['order_purchase_timestamp'].max().date()}.

- Receita total (pedidos entregues): R$ {receita_total:,.2f}
- Ticket médio por pedido: R$ {ticket_medio:,.2f}
- Tempo médio de entrega: {tempo_medio:.1f} dias (mediana: {tempo_mediano:.1f} dias)
- Pedidos entregues após a data estimada: {taxa_atraso:.1f}%
- Categoria com maior receita: {top_categoria} (R$ {por_categoria.iloc[0]:,.2f})
- Estado com maior receita: {top_estado} (R$ {por_estado.iloc[0]:,.2f})

## Top 5 categorias por receita
{por_categoria.head(5).to_string()}

## Top 5 estados por receita
{por_estado.head(5).to_string()}

## O que aprendi / o que dá para melhorar
- Limpeza de datas e junção de 4 tabelas (pedidos, itens, produtos, clientes).
- Agregações em pandas: receita mensal, por categoria e por estado.
- Estatística básica: média, mediana e taxa de atraso.
- Próximo passo: repetir a análise em SQL e comparar os mesmos números.
"""
    (BASE / "resumo.md").write_text(resumo, encoding="utf-8")
    print(resumo)
    print("Gráficos salvos em graficos/ e resumo em resumo.md")


if __name__ == "__main__":
    main()
