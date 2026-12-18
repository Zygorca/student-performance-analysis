-- Bookshop database: example queries
-- Each query starts with a "-- Q" title line, used by run_queries.py.

-- Q1: Available Technology books, cheapest first
SELECT title, author, price
FROM books
WHERE category = 'Technology'
  AND stock > 0
ORDER BY price ASC;

-- Q2: Books that are out of stock
SELECT title, category
FROM books
WHERE stock = 0
ORDER BY title;

-- Q3: Number of customers per city
SELECT city, COUNT(*) AS customers
FROM customers
GROUP BY city
ORDER BY customers DESC, city;

-- Q4: Total value of each order
SELECT o.order_id,
       c.name AS customer,
       o.order_date,
       ROUND(SUM(oi.quantity * oi.unit_price), 2) AS order_total
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
JOIN order_items AS oi ON oi.order_id = o.order_id
GROUP BY o.order_id, c.name, o.order_date
ORDER BY o.order_id;

-- Q5: Revenue per book category
SELECT b.category,
       SUM(oi.quantity) AS copies_sold,
       ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
FROM order_items AS oi
JOIN books AS b ON b.book_id = oi.book_id
GROUP BY b.category
ORDER BY revenue DESC;

-- Q6: Top 3 customers by total spend
SELECT c.name,
       c.city,
       ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_spent
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.customer_id
JOIN order_items AS oi ON oi.order_id = o.order_id
GROUP BY c.customer_id, c.name, c.city
ORDER BY total_spent DESC, c.name
LIMIT 3;

-- Q7: Best-selling books by copies sold
SELECT b.title,
       SUM(oi.quantity) AS copies_sold
FROM books AS b
JOIN order_items AS oi ON oi.book_id = b.book_id
GROUP BY b.book_id, b.title
ORDER BY copies_sold DESC, b.title
LIMIT 5;

-- Q8: Customers who have never placed an order
SELECT c.name, c.city
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL
ORDER BY c.name;

-- Q9: Monthly revenue
SELECT substr(o.order_date, 1, 7) AS month,
       ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
FROM orders AS o
JOIN order_items AS oi ON oi.order_id = o.order_id
GROUP BY month
ORDER BY month;

-- Q10: Orders above the average order total
WITH order_totals AS (
    SELECT o.order_id,
           o.customer_id,
           ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total
    FROM orders AS o
    JOIN order_items AS oi ON oi.order_id = o.order_id
    GROUP BY o.order_id, o.customer_id
)
SELECT c.name, ot.order_id, ot.total
FROM order_totals AS ot
JOIN customers AS c ON c.customer_id = ot.customer_id
WHERE ot.total > (SELECT AVG(total) FROM order_totals)
ORDER BY ot.total DESC, ot.order_id;
