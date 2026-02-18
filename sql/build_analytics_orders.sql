DROP TABLE IF EXISTS analytics_orders;

CREATE TABLE analytics_orders AS
SELECT
    o.order_id,
    o.order_purchase_timestamp,
    o.order_delivered_customer_date,
    o.order_estimated_delivery_date,

    CAST(
        julianday(o.order_delivered_customer_date)
      - julianday(o.order_estimated_delivery_date)
    AS INTEGER) AS delivery_delay_days,

    c.customer_state,

    oi.product_id,
    oi.price,
    oi.freight_value,

    p.product_category_name,
    pay.payment_value,
    r.review_score
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
LEFT JOIN order_items oi ON o.order_id = oi.order_id
LEFT JOIN products p ON oi.product_id = p.product_id
LEFT JOIN payments pay ON o.order_id = pay.order_id
LEFT JOIN reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered';
