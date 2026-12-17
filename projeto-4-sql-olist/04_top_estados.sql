-- Top 10 estados por receita (JOIN pedidos -> clientes)
WITH entregues AS (SELECT * FROM orders WHERE order_status='delivered' AND order_delivered_customer_date<>''),
receita_pedido AS (SELECT order_id, SUM(CAST(price AS REAL)) AS receita FROM order_items GROUP BY order_id)
SELECT c.customer_state AS estado, COUNT(*) AS pedidos, ROUND(SUM(r.receita),2) AS receita
FROM entregues e
JOIN receita_pedido r ON r.order_id=e.order_id
LEFT JOIN customers c ON c.customer_id=e.customer_id
GROUP BY estado ORDER BY receita DESC LIMIT 10;
