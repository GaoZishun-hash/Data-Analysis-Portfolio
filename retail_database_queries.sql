create database UK_Retail_Project;
use UK_Retail_Project;
# INSERT INTO Online_Retail SELECT * FROM Online_Retail_2;
# INSERT INTO Online_Retail SELECT * FROM Online_Retail_3;
SELECT count(*) FROM Online_Retail;
# drop table Online_Retail_2;
# drop table Online_Retail_3;
-- This creates a readable date by adding the Excel 'number' to the Excel start date
# UPDATE Online_Retail
# SET InvoiceDate = DATE_ADD('1899-12-30', INTERVAL InvoiceDate DAY);
# ALTER TABLE Online_Retail MODIFY COLUMN InvoiceDate DATETIME;
# UPDATE Online_Retail
# SET InvoiceDate = DATE_ADD('1899-12-30', INTERVAL InvoiceDate DAY)
# WHERE InvoiceDate REGEXP '^[0-9]+(\.[0-9]+)?$';
# SELECT InvoiceNo, Description, InvoiceDate
# FROM Online_Retail
# LIMIT 10;
ALTER TABLE Online_Retail MODIFY COLUMN InvoiceDate VARCHAR(255);
UPDATE Online_Retail
SET InvoiceDate = FROM_UNIXTIME((InvoiceDate - 25569) * 86400)
WHERE InvoiceDate REGEXP '^[0-9]';
ALTER TABLE Online_Retail MODIFY COLUMN InvoiceDate DATETIME;


-- ----------------------------------
SELECT
    COUNT(*) - COUNT(Description) AS missing_descriptions,
    COUNT(*) - COUNT(CustomerID) AS missing_customer_ids
FROM Online_Retail;

SELECT COUNT(*) AS total_negative_records
FROM Online_Retail
WHERE Quantity <= 0 OR UnitPrice <= 0;

SELECT InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, COUNT(*)
FROM Online_Retail
GROUP BY InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID
HAVING COUNT(*) > 1;

-- 1. Create a new table that is 'perfectly' clean
CREATE TABLE Online_Retail_Final AS
SELECT DISTINCT * FROM Online_Retail
WHERE Quantity > 0
  AND UnitPrice > 0
  AND Description IS NOT NULL;

-- 2. Check how many 'real' unique rows we have now
SELECT COUNT(*) FROM Online_Retail_Final;

SELECT
    ROUND(SUM(Quantity * UnitPrice), 2) AS Total_Sales_Value,
    COUNT(DISTINCT InvoiceNo) AS Total_Unique_Orders,
    COUNT(DISTINCT CustomerID) AS Total_Customers
FROM Online_Retail_Final;

-- The "Top 10" Report
SELECT Description,
       ROUND(SUM(Quantity * UnitPrice), 2) AS Revenue
FROM Online_Retail_Final
GROUP BY Description
ORDER BY Revenue DESC
LIMIT 10;

-- The "Monthly Trend"
SELECT DATE_FORMAT(InvoiceDate, '%Y-%m') AS Month,
       ROUND(SUM(Quantity * UnitPrice), 2) AS Monthly_Revenue
FROM Online_Retail_Final
GROUP BY Month
ORDER BY Month;

-- Identify the "Best-Seller" Portfolio
SELECT Description,
       SUM(Quantity) AS Total_Sold,
       ROUND(SUM(Quantity * UnitPrice), 2) AS Total_Revenue
FROM Online_Retail_Final
GROUP BY Description
ORDER BY Total_Revenue DESC
LIMIT 10;

