-- KPIs: só pedidos entregues, com compra e entrega preenchidas (mesmo filtro do Projeto 1)
WITH entregues AS (
  SELECT * FROM orders
  WHERE order_status='delivered'
    AND order_purchase_timestamp IS NOT NULL AND order_purchase_timestamp<>''
    AND order_delivered_customer_date IS NOT NULL AND order_delivered_customer_date<>''
),
receita_pedido AS (
  SELECT order_id, SUM(CAST(price AS REAL)) AS receita FROM order_items GROUP BY order_id
)
SELECT COUNT(*) AS pedidos_entregues,
       ROUND(SUM(r.receita),2) AS receita_total,
       ROUND(SUM(r.receita)/COUNT(*),2) AS ticket_medio,
       ROUND(AVG(julianday(e.order_delivered_customer_date)-julianday(e.order_purchase_timestamp)),1) AS entrega_media_dias,
       ROUND(100.0*AVG(CASE WHEN e.order_delivered_customer_date>e.order_estimated_delivery_date THEN 1 ELSE 0 END),1) AS pct_apos_estimada
FROM entregues e LEFT JOIN receita_pedido r ON r.order_id=e.order_id;
