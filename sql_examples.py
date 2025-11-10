"""
SQL Examples and Practice Queries
Useful SQL queries for data analysis
"""
from database_setup import DatabaseManager
import pandas as pd


def run_sql_examples():
    """Run example SQL queries for learning"""
    db = DatabaseManager()
    
    print("=" * 70)
    print("SQL QUERY EXAMPLES FOR DATA ANALYSIS")
    print("=" * 70)
    
    # Example 1: Basic SELECT with WHERE
    print("\n1. BASIC SELECT WITH FILTERING")
    print("-" * 70)
    query1 = """
    SELECT customer_id, name, age, purchase_amount
    FROM customers
    WHERE purchase_amount > 200
    ORDER BY purchase_amount DESC
    LIMIT 10;
    """
    result1 = db.execute_query(query1)
    print(result1.to_string(index=False))
    
    # Example 2: Aggregation with GROUP BY
    print("\n2. AGGREGATION WITH GROUP BY")
    print("-" * 70)
    query2 = """
    SELECT 
        country,
        COUNT(*) as customer_count,
        AVG(purchase_amount) as avg_purchase,
        SUM(purchase_amount) as total_revenue
    FROM customers
    GROUP BY country
    ORDER BY total_revenue DESC;
    """
    result2 = db.execute_query(query2)
    print(result2.to_string(index=False))
    
    # Example 3: JOIN operation
    print("\n3. JOIN OPERATION (Customers with Reviews)")
    print("-" * 70)
    query3 = """
    SELECT 
        c.customer_id,
        c.name,
        c.purchase_amount,
        COUNT(r.review_id) as review_count,
        AVG(r.rating) as avg_rating
    FROM customers c
    LEFT JOIN customer_reviews r ON c.customer_id = r.customer_id
    GROUP BY c.customer_id, c.name, c.purchase_amount
    HAVING review_count > 0
    ORDER BY avg_rating DESC;
    """
    result3 = db.execute_query(query3)
    print(result3.to_string(index=False))
    
    # Example 4: Subquery
    print("\n4. SUBQUERY - Customers above average purchase")
    print("-" * 70)
    query4 = """
    SELECT 
        customer_id,
        name,
        purchase_amount,
        (SELECT AVG(purchase_amount) FROM customers) as avg_purchase_all
    FROM customers
    WHERE purchase_amount > (SELECT AVG(purchase_amount) FROM customers)
    ORDER BY purchase_amount DESC;
    """
    result4 = db.execute_query(query4)
    print(result4.to_string(index=False))
    
    # Example 5: CASE statement (conditional logic)
    print("\n5. CASE STATEMENT (Customer Segmentation)")
    print("-" * 70)
    query5 = """
    SELECT 
        customer_id,
        name,
        purchase_amount,
        CASE 
            WHEN purchase_amount > 300 THEN 'VIP'
            WHEN purchase_amount > 150 THEN 'Premium'
            WHEN purchase_amount > 50 THEN 'Standard'
            ELSE 'Basic'
        END as customer_segment
    FROM customers
    ORDER BY purchase_amount DESC;
    """
    result5 = db.execute_query(query5)
    print(result5.to_string(index=False))
    
    # Example 6: Window Functions (if supported)
    print("\n6. RANKING WITH WINDOW FUNCTIONS")
    print("-" * 70)
    query6 = """
    SELECT 
        customer_id,
        name,
        purchase_amount,
        RANK() OVER (ORDER BY purchase_amount DESC) as purchase_rank,
        ROW_NUMBER() OVER (PARTITION BY country ORDER BY purchase_amount DESC) as country_rank
    FROM customers
    ORDER BY purchase_amount DESC
    LIMIT 15;
    """
    result6 = db.execute_query(query6)
    print(result6.to_string(index=False))
    
    # Example 7: Date functions
    print("\n7. DATE FUNCTIONS")
    print("-" * 70)
    query7 = """
    SELECT 
        customer_id,
        name,
        registration_date,
        purchase_amount,
        julianday('now') - julianday(registration_date) as days_since_registration
    FROM customers
    ORDER BY days_since_registration DESC
    LIMIT 10;
    """
    result7 = db.execute_query(query7)
    print(result7.to_string(index=False))
    
    # Example 8: Multiple aggregations
    print("\n8. MULTIPLE AGGREGATIONS BY CITY")
    print("-" * 70)
    query8 = """
    SELECT 
        city,
        COUNT(*) as total_customers,
        AVG(age) as avg_age,
        AVG(purchase_amount) as avg_purchase,
        MIN(purchase_amount) as min_purchase,
        MAX(purchase_amount) as max_purchase,
        SUM(purchase_amount) as total_revenue
    FROM customers
    GROUP BY city
    HAVING total_customers > 5
    ORDER BY total_revenue DESC;
    """
    result8 = db.execute_query(query8)
    print(result8.to_string(index=False))
    
    db.close()
    
    print("\n" + "=" * 70)
    print("SQL EXAMPLES COMPLETE!")
    print("=" * 70)
    print("\n💡 Tips for Learning SQL:")
    print("   - Start with SELECT, FROM, WHERE")
    print("   - Learn GROUP BY and aggregations (COUNT, SUM, AVG)")
    print("   - Master JOINs (INNER, LEFT, RIGHT)")
    print("   - Practice subqueries and window functions")
    print("   - Use CASE statements for conditional logic")


if __name__ == "__main__":
    run_sql_examples()

