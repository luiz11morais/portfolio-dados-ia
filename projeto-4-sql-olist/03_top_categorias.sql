-- Top 10 categorias por receita (JOIN itens -> produtos, só entregues)
SELECT p.product_category_name AS categoria,
       COUNT(*) AS itens, ROUND(SUM(CAST(i.price AS REAL)),2) AS receita
FROM order_items i
JOIN orders o ON o.order_id=i.order_id AND o.order_status='delivered' AND o.order_delivered_customer_date<>''
LEFT JOIN products p ON p.product_id=i.product_id
GROUP BY categoria ORDER BY receita DESC LIMIT 10;
