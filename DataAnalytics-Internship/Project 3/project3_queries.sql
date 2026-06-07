USE decodelabs_project3;
SELECT DATABASE();
SHOW TABLES;
SELECT * FROM orders LIMIT 5;
SELECT COUNT(*) FROM orders;
SHOW TABLES;
SELECT COUNT(*) FROM orders;
SELECT Product, Quantity, TotalPrice
FROM orders;
SELECT *
FROM orders
WHERE TotalPrice > 2000;
SELECT *
FROM orders
WHERE PaymentMethod = 'Credit Card';
SELECT Product, TotalPrice
FROM orders
ORDER BY TotalPrice DESC;
SELECT Product,
       COUNT(*) AS TotalOrders
FROM orders
GROUP BY Product;
SELECT Product,
       AVG(TotalPrice) AS AverageSales
FROM orders
GROUP BY Product;
SELECT Product,
       SUM(TotalPrice) AS Revenue
FROM orders
GROUP BY Product
ORDER BY Revenue DESC;
SELECT PaymentMethod,
       COUNT(*) AS Orders
FROM orders
GROUP BY PaymentMethod;
SELECT OrderStatus,
       COUNT(*) AS Orders
FROM orders
GROUP BY OrderStatus;
SELECT OrderID,
       Product,
       TotalPrice
FROM orders
ORDER BY TotalPrice DESC
LIMIT 5;
SELECT CouponCode,
       COUNT(*) AS UsageCount
FROM orders
GROUP BY CouponCode;
SELECT ReferralSource,
       COUNT(*) AS TotalOrders
FROM orders
GROUP BY ReferralSource;
SELECT ReferralSource,
       SUM(TotalPrice) AS Revenue
FROM orders
GROUP BY ReferralSource
ORDER BY Revenue DESC;
DESCRIBE orders;