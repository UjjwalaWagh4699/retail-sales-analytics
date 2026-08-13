SELECT *
FROM sales;

SELECT COUNT(*) AS total_records
FROM sales;

SELECT SUM(Sales) AS total_sales
FROM sales;

SELECT SUM(Profit) AS total_profit
FROM sales;

SELECT AVG(Sales) AS average_sales
FROM sales;

SELECT MAX(Sales) AS maximum_sales
FROM sales;

SELECT MIN(Sales) AS minimum_sales
FROM sales;

SELECT SUM(Quantity) AS total_quantity
FROM sales;

SELECT SUM(Quantity) AS total_quantity
FROM sales;

SELECT COUNT(DISTINCT "Customer ID") AS total_customers
FROM sales;

conn = sqlite3.connect("sales.db")

queries = {
    "Total Sales": "SELECT SUM(Sales) AS total_sales FROM sales",
    "Total Profit": "SELECT SUM(Profit) AS total_profit FROM sales",
    "Total Orders": "SELECT COUNT(*) AS total_orders FROM sales",
    "Top Products": """
        SELECT "Product Name", SUM(Sales) AS total_sales
        FROM sales
        GROUP BY "Product Name"
        ORDER BY total_sales DESC
        LIMIT 10
    """,
    "Category Sales": """
        SELECT Category, SUM(Sales) AS total_sales
        FROM sales
        GROUP BY Category
        ORDER BY total_sales DESC
    """
}

for name, query in queries.items():
    print("\n" + name)
    print(pd.read_sql_query(query, conn))

conn.close()