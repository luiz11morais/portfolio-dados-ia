-- Onde a entrega mais atrasa? (mín. 500 pedidos, para não distorcer)
SELECT c.customer_state AS estado, COUNT(*) AS pedidos,
       ROUND(AVG(julianday(o.order_delivered_customer_date)-julianday(o.order_purchase_timestamp)),1) AS entrega_media_dias,
       ROUND(100.0*AVG(CASE WHEN o.order_delivered_customer_date>o.order_estimated_delivery_date THEN 1 ELSE 0 END),1) AS pct_apos_estimada
FROM orders o LEFT JOIN customers c ON c.customer_id=o.customer_id
WHERE o.order_status='delivered' AND o.order_delivered_customer_date<>''
GROUP BY estado HAVING COUNT(*)>=500
ORDER BY pct_apos_estimada DESC LIMIT 10;
