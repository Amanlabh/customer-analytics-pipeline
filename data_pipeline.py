"""
Data Pipeline: Ingestion, Cleaning, and Transformation
Handles both structured (CSV) and unstructured (JSON) data
"""
import pandas as pd
import json
import os
from pathlib import Path
from typing import Dict, List, Any
import logging
from config import RAW_DATA_DIR, PROCESSED_DATA_DIR

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DataIngestion:
    """Handles data ingestion from multiple sources"""
    
    @staticmethod
    def ingest_csv(file_path: str) -> pd.DataFrame:
        """Ingest structured data from CSV file"""
        try:
            logger.info(f"Ingesting CSV data from {file_path}")
            df = pd.read_csv(file_path)
            logger.info(f"Successfully ingested {len(df)} rows from CSV")
            return df
        except Exception as e:
            logger.error(f"Error ingesting CSV: {str(e)}")
            raise
    
    @staticmethod
    def ingest_json(file_path: str) -> List[Dict[str, Any]]:
        """Ingest unstructured data from JSON file"""
        try:
            logger.info(f"Ingesting JSON data from {file_path}")
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            logger.info(f"Successfully ingested {len(data)} records from JSON")
            return data
        except Exception as e:
            logger.error(f"Error ingesting JSON: {str(e)}")
            raise
    
    @staticmethod
    def ingest_text_file(file_path: str) -> str:
        """Ingest unstructured text data"""
        try:
            logger.info(f"Ingesting text data from {file_path}")
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            logger.info(f"Successfully ingested text file ({len(content)} characters)")
            return content
        except Exception as e:
            logger.error(f"Error ingesting text file: {str(e)}")
            raise


class DataCleaning:
    """Handles data cleaning operations"""
    
    @staticmethod
    def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
        """Clean structured data"""
        logger.info("Starting data cleaning process")
        original_rows = len(df)
        
        # Remove duplicates
        df = df.drop_duplicates()
        logger.info(f"Removed {original_rows - len(df)} duplicate rows")
        
        # Handle missing values
        # Fill numeric columns with median
        numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
        for col in numeric_cols:
            if df[col].isna().sum() > 0:
                median_val = df[col].median()
                df[col].fillna(median_val, inplace=True)
                logger.info(f"Filled {df[col].isna().sum()} missing values in {col} with median")
        
        # Fill categorical columns with mode
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if df[col].isna().sum() > 0:
                mode_val = df[col].mode()[0] if len(df[col].mode()) > 0 else 'Unknown'
                df[col].fillna(mode_val, inplace=True)
                logger.info(f"Filled missing values in {col} with mode")
        
        # Remove outliers using IQR method for numeric columns
        for col in numeric_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            outliers_count = len(df[(df[col] < lower_bound) | (df[col] > upper_bound)])
            if outliers_count > 0:
                df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
                logger.info(f"Removed {outliers_count} outliers from {col}")
        
        logger.info(f"Data cleaning complete. Final rows: {len(df)}")
        return df
    
    @staticmethod
    def clean_json_data(json_data: List[Dict]) -> List[Dict]:
        """Clean unstructured JSON data"""
        logger.info("Cleaning JSON data")
        cleaned_data = []
        
        for record in json_data:
            # Remove None values
            cleaned_record = {k: v for k, v in record.items() if v is not None}
            # Normalize string values (strip whitespace)
            cleaned_record = {
                k: v.strip() if isinstance(v, str) else v 
                for k, v in cleaned_record.items()
            }
            cleaned_data.append(cleaned_record)
        
        logger.info(f"Cleaned {len(cleaned_data)} JSON records")
        return cleaned_data


class DataTransformation:
    """Handles data transformation operations"""
    
    @staticmethod
    def transform_customer_data(df: pd.DataFrame) -> pd.DataFrame:
        """Transform customer data for analysis"""
        logger.info("Starting data transformation")
        
        # Create derived features
        if 'age' in df.columns and 'purchase_amount' in df.columns:
            df['age_group'] = pd.cut(
                df['age'], 
                bins=[0, 25, 35, 45, 100], 
                labels=['Young', 'Adult', 'Middle-aged', 'Senior']
            )
        
        if 'purchase_amount' in df.columns:
            df['purchase_category'] = pd.cut(
                df['purchase_amount'],
                bins=[0, 50, 100, 200, float('inf')],
                labels=['Low', 'Medium', 'High', 'Very High']
            )
        
        # Normalize numeric columns (optional, for ML models)
        numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
        if 'purchase_amount' in numeric_cols:
            df['purchase_amount_normalized'] = (
                (df['purchase_amount'] - df['purchase_amount'].min()) / 
                (df['purchase_amount'].max() - df['purchase_amount'].min())
            )
        
        # Encode categorical variables
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if col not in ['customer_id', 'name', 'email']:  # Exclude ID columns
                df[f'{col}_encoded'] = pd.Categorical(df[col]).codes
        
        logger.info("Data transformation complete")
        return df
    
    @staticmethod
    def merge_structured_unstructured(
        structured_df: pd.DataFrame, 
        unstructured_data: List[Dict]
    ) -> pd.DataFrame:
        """Merge structured and unstructured data"""
        logger.info("Merging structured and unstructured data")
        
        # Convert unstructured JSON to DataFrame
        unstructured_df = pd.DataFrame(unstructured_data)
        
        # Merge on common key (e.g., customer_id)
        if 'customer_id' in structured_df.columns and 'customer_id' in unstructured_df.columns:
            merged_df = pd.merge(
                structured_df, 
                unstructured_df, 
                on='customer_id', 
                how='left'
            )
            logger.info(f"Merged data: {len(merged_df)} rows")
            return merged_df
        else:
            logger.warning("No common key found for merging")
            return structured_df


class DataPipeline:
    """Main pipeline orchestrator"""
    
    def __init__(self):
        self.ingestion = DataIngestion()
        self.cleaning = DataCleaning()
        self.transformation = DataTransformation()
    
    def run_pipeline(self, csv_path: str = None, json_path: str = None) -> pd.DataFrame:
        """Run the complete data pipeline"""
        logger.info("=" * 50)
        logger.info("Starting Data Pipeline")
        logger.info("=" * 50)
        
        # Step 1: Ingestion
        structured_data = None
        unstructured_data = None
        
        if csv_path and os.path.exists(csv_path):
            structured_data = self.ingestion.ingest_csv(csv_path)
        
        if json_path and os.path.exists(json_path):
            unstructured_data = self.ingestion.ingest_json(json_path)
        
        # Step 2: Cleaning
        if structured_data is not None:
            structured_data = self.cleaning.clean_dataframe(structured_data)
        
        if unstructured_data is not None:
            unstructured_data = self.cleaning.clean_json_data(unstructured_data)
        
        # Step 3: Transformation
        if structured_data is not None:
            structured_data = self.transformation.transform_customer_data(structured_data)
        
        # Step 4: Merge if both exist
        if structured_data is not None and unstructured_data is not None:
            final_data = self.transformation.merge_structured_unstructured(
                structured_data, 
                unstructured_data
            )
        elif structured_data is not None:
            final_data = structured_data
        else:
            raise ValueError("No data available after processing")
        
        # Step 5: Save processed data
        output_path = PROCESSED_DATA_DIR / "processed_data.csv"
        final_data.to_csv(output_path, index=False)
        logger.info(f"Processed data saved to {output_path}")
        
        logger.info("=" * 50)
        logger.info("Data Pipeline Complete")
        logger.info("=" * 50)
        
        return final_data


if __name__ == "__main__":
    # Example usage
    pipeline = DataPipeline()
    
    # Run pipeline with sample data
    csv_file = RAW_DATA_DIR / "customers.csv"
    json_file = RAW_DATA_DIR / "customer_reviews.json"
    
    if csv_file.exists():
        result = pipeline.run_pipeline(str(csv_file), str(json_file) if json_file.exists() else None)
        print(f"\nPipeline completed successfully!")
        print(f"Final dataset shape: {result.shape}")
        print(f"\nFirst few rows:")
        print(result.head())

