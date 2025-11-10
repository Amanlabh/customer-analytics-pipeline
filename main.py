"""
Main script to run the complete data science pipeline
Orchestrates data ingestion, cleaning, transformation, SQL operations, and ML
"""
import logging
from pathlib import Path
from data_pipeline import DataPipeline
from database_setup import DatabaseManager
from ml_pipeline import run_ml_pipeline
from config import RAW_DATA_DIR, PROCESSED_DATA_DIR

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def main():
    """Run the complete data science pipeline"""
    print("\n" + "=" * 70)
    print(" " * 20 + "DATA SCIENCE PIPELINE")
    print("=" * 70 + "\n")
    
    # Step 1: Generate sample data (if not exists)
    csv_file = RAW_DATA_DIR / "customers.csv"
    json_file = RAW_DATA_DIR / "customer_reviews.json"
    
    if not csv_file.exists():
        logger.info("Sample data not found. Generating sample data...")
        from generate_sample_data import main as generate_data
        generate_data()
    
    # Step 2: Run Data Pipeline
    logger.info("\n" + "=" * 70)
    logger.info("STEP 1: DATA INGESTION, CLEANING & TRANSFORMATION")
    logger.info("=" * 70)
    
    pipeline = DataPipeline()
    processed_data = pipeline.run_pipeline(
        csv_path=str(csv_file),
        json_path=str(json_file) if json_file.exists() else None
    )
    
    print(f"\n✓ Processed data shape: {processed_data.shape}")
    print(f"✓ Columns: {list(processed_data.columns)}")
    
    # Step 3: Setup Database and Load Data
    logger.info("\n" + "=" * 70)
    logger.info("STEP 2: DATABASE SETUP & SQL OPERATIONS")
    logger.info("=" * 70)
    
    db = DatabaseManager()
    db.create_schema()
    
    # Prepare customer data for database
    customer_cols = [col for col in processed_data.columns if col in [
        'customer_id', 'name', 'email', 'age', 'city', 'country',
        'registration_date', 'purchase_amount', 'purchase_count',
        'age_group', 'purchase_category'
    ]]
    
    if customer_cols:
        customers_df = processed_data[customer_cols].copy()
        db.insert_dataframe(customers_df, 'customers', if_exists='replace')
    
    # Load and insert review data if available
    if json_file.exists():
        import json
        with open(json_file, 'r') as f:
            reviews = json.load(f)
        if reviews:
            import pandas as pd
            reviews_df = pd.DataFrame(reviews)
            db.insert_dataframe(reviews_df, 'customer_reviews', if_exists='replace')
    
    # Display SQL Analytics
    print("\n" + "-" * 70)
    print("CUSTOMER STATISTICS (SQL Query)")
    print("-" * 70)
    stats = db.get_customer_statistics()
    print(stats.to_string(index=False))
    
    print("\n" + "-" * 70)
    print("PURCHASE ANALYSIS BY CATEGORY (SQL Query)")
    print("-" * 70)
    purchase_analysis = db.get_purchase_analysis()
    print(purchase_analysis.to_string(index=False))
    
    print("\n" + "-" * 70)
    print("AGE GROUP ANALYSIS (SQL Query)")
    print("-" * 70)
    age_analysis = db.get_age_group_analysis()
    print(age_analysis.to_string(index=False))
    
    print("\n" + "-" * 70)
    print("TOP 10 CUSTOMERS (SQL Query)")
    print("-" * 70)
    top_customers = db.get_top_customers(10)
    print(top_customers.to_string(index=False))
    
    db.close()
    
    # Step 4: Machine Learning Pipeline
    logger.info("\n" + "=" * 70)
    logger.info("STEP 3: MACHINE LEARNING PIPELINE")
    logger.info("=" * 70)
    
    run_ml_pipeline()
    
    # Final Summary
    print("\n" + "=" * 70)
    print(" " * 25 + "PIPELINE COMPLETE!")
    print("=" * 70)
    print("\n✓ Data ingested and processed")
    print("✓ Data stored in SQLite database")
    print("✓ SQL analytics performed")
    print("✓ ML models trained and saved")
    print(f"\n📁 Check the following directories:")
    print(f"   - Processed data: {PROCESSED_DATA_DIR}")
    print(f"   - Database: database/customer_analytics.db")
    print(f"   - Models: models/")
    print("\n" + "=" * 70 + "\n")


if __name__ == "__main__":
    main()

