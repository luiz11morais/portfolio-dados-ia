-- Receita por mês de compra
WITH entregues AS (SELECT * FROM orders WHERE order_status='delivered' AND order_delivered_customer_date<>''),
receita_pedido AS (SELECT order_id, SUM(CAST(price AS REAL)) AS receita FROM order_items GROUP BY order_id)
SELECT strftime('%Y-%m', e.order_purchase_timestamp) AS mes,
       COUNT(*) AS pedidos, ROUND(SUM(r.receita),2) AS receita
FROM entregues e JOIN receita_pedido r ON r.order_id=e.order_id
GROUP BY mes ORDER BY mes;
