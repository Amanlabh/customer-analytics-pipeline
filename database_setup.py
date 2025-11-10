"""
SQL Database Setup and Operations
Creates database schema and handles SQL operations
"""
import sqlite3
import pandas as pd
from sqlalchemy import create_engine, text
from pathlib import Path
import logging
from config import DATABASE_URL, DB_PATH

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manages database operations"""
    
    def __init__(self, db_path: str = None):
        self.db_path = db_path or DB_PATH
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.engine = create_engine(DATABASE_URL)
        self.conn = sqlite3.connect(str(self.db_path))
        logger.info(f"Connected to database: {self.db_path}")
    
    def create_schema(self):
        """Create database schema"""
        logger.info("Creating database schema...")
        
        schema_sql = """
        -- Customers table (structured data)
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT,
            age INTEGER,
            city TEXT,
            country TEXT,
            registration_date TEXT,
            purchase_amount REAL,
            purchase_count INTEGER,
            age_group TEXT,
            purchase_category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        -- Customer reviews table (unstructured data converted to structured)
        CREATE TABLE IF NOT EXISTS customer_reviews (
            review_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            review_text TEXT,
            rating INTEGER,
            review_date TEXT,
            sentiment TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        );
        
        -- Analytics table for aggregated metrics
        CREATE TABLE IF NOT EXISTS customer_analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            metric_name TEXT,
            metric_value REAL,
            calculation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        -- Create indexes for better query performance
        CREATE INDEX IF NOT EXISTS idx_customer_id ON customers(customer_id);
        CREATE INDEX IF NOT EXISTS idx_review_customer_id ON customer_reviews(customer_id);
        CREATE INDEX IF NOT EXISTS idx_customer_age ON customers(age);
        CREATE INDEX IF NOT EXISTS idx_purchase_amount ON customers(purchase_amount);
        """
        
        cursor = self.conn.cursor()
        cursor.executescript(schema_sql)
        self.conn.commit()
        logger.info("Database schema created successfully")
    
    def insert_dataframe(self, df: pd.DataFrame, table_name: str, if_exists: str = 'replace'):
        """Insert DataFrame into SQL table"""
        logger.info(f"Inserting data into {table_name} table...")
        df.to_sql(table_name, self.engine, if_exists=if_exists, index=False)
        logger.info(f"Successfully inserted {len(df)} rows into {table_name}")
    
    def execute_query(self, query: str) -> pd.DataFrame:
        """Execute SQL query and return results as DataFrame"""
        logger.info(f"Executing query: {query[:100]}...")
        result = pd.read_sql_query(query, self.conn)
        return result
    
    def get_customer_statistics(self) -> pd.DataFrame:
        """Get customer statistics using SQL"""
        query = """
        SELECT 
            COUNT(*) as total_customers,
            AVG(age) as avg_age,
            AVG(purchase_amount) as avg_purchase_amount,
            SUM(purchase_amount) as total_revenue,
            COUNT(DISTINCT city) as unique_cities,
            COUNT(DISTINCT country) as unique_countries
        FROM customers;
        """
        return self.execute_query(query)
    
    def get_purchase_analysis(self) -> pd.DataFrame:
        """Analyze purchases by category"""
        query = """
        SELECT 
            purchase_category,
            COUNT(*) as customer_count,
            AVG(purchase_amount) as avg_purchase,
            SUM(purchase_amount) as total_revenue
        FROM customers
        GROUP BY purchase_category
        ORDER BY total_revenue DESC;
        """
        return self.execute_query(query)
    
    def get_age_group_analysis(self) -> pd.DataFrame:
        """Analyze customers by age group"""
        query = """
        SELECT 
            age_group,
            COUNT(*) as customer_count,
            AVG(purchase_amount) as avg_purchase,
            AVG(age) as avg_age
        FROM customers
        GROUP BY age_group
        ORDER BY avg_purchase DESC;
        """
        return self.execute_query(query)
    
    def get_top_customers(self, limit: int = 10) -> pd.DataFrame:
        """Get top customers by purchase amount"""
        query = f"""
        SELECT 
            customer_id,
            name,
            email,
            purchase_amount,
            purchase_count,
            city,
            country
        FROM customers
        ORDER BY purchase_amount DESC
        LIMIT {limit};
        """
        return self.execute_query(query)
    
    def get_customer_reviews_summary(self) -> pd.DataFrame:
        """Get summary of customer reviews"""
        query = """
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
        return self.execute_query(query)
    
    def close(self):
        """Close database connection"""
        self.conn.close()
        logger.info("Database connection closed")


if __name__ == "__main__":
    # Example usage
    db = DatabaseManager()
    db.create_schema()
    
    # Example: Load processed data and insert into database
    from config import PROCESSED_DATA_DIR
    
    processed_file = PROCESSED_DATA_DIR / "processed_data.csv"
    if processed_file.exists():
        df = pd.read_csv(processed_file)
        
        # Insert into customers table
        # Select only relevant columns for customers table
        customer_cols = [col for col in df.columns if col in [
            'customer_id', 'name', 'email', 'age', 'city', 'country', 
            'registration_date', 'purchase_amount', 'purchase_count',
            'age_group', 'purchase_category'
        ]]
        
        if customer_cols:
            customers_df = df[customer_cols].copy()
            db.insert_dataframe(customers_df, 'customers')
        
        # Display statistics
        print("\n=== Customer Statistics ===")
        print(db.get_customer_statistics())
        
        print("\n=== Purchase Analysis ===")
        print(db.get_purchase_analysis())
        
        print("\n=== Age Group Analysis ===")
        print(db.get_age_group_analysis())
        
        print("\n=== Top 10 Customers ===")
        print(db.get_top_customers(10))
    
    db.close()

