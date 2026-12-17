"""Projeto 2 — Dashboard de vendas em Excel (Olist).

Reaproveita a mesma base e os mesmos critérios do Projeto 1
(só pedidos entregues, receita = soma dos itens) e gera um
arquivo Excel pronto para abrir e para importar no Power BI:
- aba Dashboard: KPIs + tabelas + gráficos
- abas de dados: receita mensal, por categoria, por estado,
  e tempo de entrega

Como rodar:
    pip install -r requirements.txt
    python gerar_dashboard.py
"""
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

BASE = Path(__file__).parent
PROJETO1 = BASE.parent / "projeto-1-analise-vendas-olist"
DATA = PROJETO1 / "data"
SAIDA = BASE / "dashboard_vendas_olist.xlsx"

AZUL = "1F4E78"
AZUL_CLARO = "D9E2F3"
BRANCO = "FFFFFF"


def titulo(ws, texto):
    ws["A1"] = texto
    ws["A1"].font = Font(size=16, bold=True, color=AZUL)


def cabecalho(ws, linha, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=linha, column=c)
        cell.font = Font(bold=True, color=BRANCO)
        cell.fill = PatternFill("solid", fgColor=AZUL)


def tabela(ws, linha_inicial, headers, rows, formatos=None):
    for j, h in enumerate(headers, start=1):
        ws.cell(row=linha_inicial, column=j, value=h)
    cabecalho(ws, linha_inicial, len(headers))
    for i, row in enumerate(rows, start=linha_inicial + 1):
        for j, v in enumerate(row, start=1):
            cell = ws.cell(row=i, column=j, value=v)
            if formatos and j in formatos:
                cell.number_format = formatos[j]
    for j in range(1, len(headers) + 1):
        larg = max(len(str(headers[j - 1])) + 2,
                   max((len(str(r[j - 1])) for r in rows), default=10) + 2)
        ws.column_dimensions[get_column_letter(j)].width = min(larg, 32)
    return linha_inicial + len(rows)


def main():
    pedidos = pd.read_csv(
        DATA / "olist_orders_dataset.csv",
        parse_dates=["order_purchase_timestamp",
                     "order_delivered_customer_date",
                     "order_estimated_delivery_date"],
    )
    itens = pd.read_csv(DATA / "olist_order_items_dataset.csv")
    produtos = pd.read_csv(DATA / "olist_products_dataset.csv")
    clientes = pd.read_csv(DATA / "olist_customers_dataset.csv")

    entregues = pedidos[pedidos["order_status"] == "delivered"].copy()
    entregues = entregues.dropna(
        subset=["order_purchase_timestamp", "order_delivered_customer_date"])
    entregues["tempo_entrega_dias"] = (
        entregues["order_delivered_customer_date"]
        - entregues["order_purchase_timestamp"]).dt.total_seconds() / 86400
    entregues["atrasado"] = (
        entregues["order_delivered_customer_date"]
        > entregues["order_estimated_delivery_date"])
    entregues["mes"] = entregues["order_purchase_timestamp"].dt.to_period("M").astype(str)

    receita = itens.groupby("order_id")["price"].sum().rename("receita")
    df = entregues.merge(receita, on="order_id", how="left")
    df = df.merge(clientes[["customer_id", "customer_state"]],
                  on="customer_id", how="left")
    itens_entregues = itens[itens["order_id"].isin(entregues["order_id"])]
    itens_cat = itens_entregues.merge(
        produtos[["product_id", "product_category_name"]],
        on="product_id", how="left")

    pedidos_unicos = df.drop_duplicates("order_id")
    n = len(entregues)
    receita_total = float(pedidos_unicos["receita"].sum())
    ticket = receita_total / n
    tempo_medio = float(entregues["tempo_entrega_dias"].mean())
    tempo_mediano = float(entregues["tempo_entrega_dias"].median())
    taxa_atraso = float(entregues["atrasado"].mean() * 100)

    mensal = pedidos_unicos.groupby("mes")["receita"].sum().reset_index()
    mensal["pedidos"] = pedidos_unicos.groupby("mes").size().values
    por_categoria = (itens_cat.groupby("product_category_name")["price"]
                     .sum().sort_values(ascending=False).head(10).reset_index())
    por_estado = (pedidos_unicos.groupby("customer_state")["receita"]
                  .sum().sort_values(ascending=False).head(10).reset_index())

    wb = Workbook()

    # ---- Dashboard ----
    ws = wb.active
    ws.title = "Dashboard"
    titulo(ws, "Dashboard — Vendas do e-commerce brasileiro (Olist, 2016–2018)")
    ws["A2"] = "Base pública Olist · só pedidos entregues · receita = soma dos itens"
    ws["A2"].font = Font(italic=True, size=10)

    kpis = [("Pedidos entregues", n, "#,##0"),
            ("Receita total (R$)", receita_total, 'R$ #,##0.00'),
            ("Ticket médio (R$)", ticket, 'R$ #,##0.00'),
            ("Tempo médio de entrega (dias)", round(tempo_medio, 1), '0.0'),
            ("Mediana de entrega (dias)", round(tempo_mediano, 1), '0.0'),
            ("% entregas após a data estimada", round(taxa_atraso, 1) / 100, '0.0%')]
    ws["A4"] = "Indicadores"
    ws["A4"].font = Font(bold=True, size=12, color=AZUL)
    for i, (nome, valor, fmt) in enumerate(kpis, start=5):
        ws.cell(row=i, column=1, value=nome).font = Font(bold=True)
        c = ws.cell(row=i, column=2, value=valor)
        c.number_format = fmt
    ws.column_dimensions["A"].width = 38
    ws.column_dimensions["B"].width = 20

    linha = 12
    ws.cell(row=linha, column=1, value="Receita mensal").font = Font(bold=True, size=12, color=AZUL)
    fim_mensal = tabela(ws, linha + 1, ["Mês", "Receita (R$)", "Pedidos"],
                        [(r.mes, float(r.receita), int(r.pedidos)) for r in mensal.itertuples()],
                        {2: 'R$ #,##0.00', 3: '#,##0'})
    chart = BarChart()
    chart.type = "col"
    chart.title = "Receita mensal (R$)"
    chart.y_axis.title = "R$"
    chart.x_axis.title = "Mês"
    chart.height = 7.5
    chart.width = 15
    chart.data = Reference(ws, min_col=2, min_row=linha + 1, max_row=fim_mensal)
    chart.cats = Reference(ws, min_col=1, min_row=linha + 2, max_row=fim_mensal)
    chart.shape = 4
    ws.add_chart(chart, f"D{linha}")

    linha2 = fim_mensal + 2
    ws.cell(row=linha2, column=1, value="Top 10 categorias por receita").font = Font(bold=True, size=12, color=AZUL)
    fim_cat = tabela(ws, linha2 + 1, ["Categoria", "Receita (R$)"],
                     [(r.product_category_name, float(r.price)) for r in por_categoria.itertuples()],
                     {2: 'R$ #,##0.00'})
    chart2 = BarChart()
    chart2.type = "bar"
    chart2.title = "Top 10 categorias por receita"
    chart2.height = 7.5
    chart2.width = 15
    chart2.data = Reference(ws, min_col=2, min_row=linha2 + 1, max_row=fim_cat)
    chart2.cats = Reference(ws, min_col=1, min_row=linha2 + 2, max_row=fim_cat)
    ws.add_chart(chart2, f"D{linha2}")

    linha3 = fim_cat + 2
    ws.cell(row=linha3, column=1, value="Top 10 estados por receita").font = Font(bold=True, size=12, color=AZUL)
    tabela(ws, linha3 + 1, ["Estado", "Receita (R$)"],
           [(r.customer_state, float(r.receita)) for r in por_estado.itertuples()],
           {2: 'R$ #,##0.00'})

    # ---- Abas de dados ----
    def aba_dados(nome, headers, rows, formatos=None):
        w = wb.create_sheet(nome)
        tabela(w, 1, headers, rows, formatos)
        return w

    aba_dados("Receita mensal", ["Mês", "Receita (R$)", "Pedidos"],
              [(r.mes, float(r.receita), int(r.pedidos)) for r in mensal.itertuples()],
              {2: 'R$ #,##0.00', 3: '#,##0'})
    aba_dados("Por categoria", ["Categoria", "Receita (R$)"],
              [(r.product_category_name, float(r.price)) for r in por_categoria.itertuples()],
              {2: 'R$ #,##0.00'})
    aba_dados("Por estado", ["Estado", "Receita (R$)"],
              [(r.customer_state, float(r.receita)) for r in por_estado.itertuples()],
              {2: 'R$ #,##0.00'})

    wb.save(SAIDA)
    print(f"Dashboard salvo em {SAIDA}")
    print(f"Pedidos: {n:,} | Receita: R$ {receita_total:,.2f} | "
          f"Ticket: R$ {ticket:,.2f} | Entrega média: {tempo_medio:.1f} dias | "
          f"Atraso: {taxa_atraso:.1f}%")
    assert n == 96470, n
    assert abs(receita_total - 13220248.93) < 1.0, receita_total


if __name__ == "__main__":
    main()
