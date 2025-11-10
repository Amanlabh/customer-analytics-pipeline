"""
Machine Learning Pipeline
Trains and evaluates ML models using scikit-learn
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix,
    mean_squared_error, r2_score, mean_absolute_error
)
import joblib
import logging
from pathlib import Path
from config import MODELS_DIR, DATABASE_URL
from database_setup import DatabaseManager

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class MLPipeline:
    """Machine Learning Pipeline for customer analytics"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.model = None
        self.model_type = None  # 'classification' or 'regression'
    
    def prepare_features(self, df: pd.DataFrame, target_column: str) -> tuple:
        """Prepare features and target for ML model"""
        logger.info(f"Preparing features for target: {target_column}")
        
        # Separate features and target
        X = df.drop(columns=[target_column], errors='ignore')
        y = df[target_column]
        
        # Remove non-numeric columns that aren't useful for ML
        columns_to_drop = ['customer_id', 'name', 'email', 'registration_date']
        X = X.drop(columns=[col for col in columns_to_drop if col in X.columns], errors='ignore')
        
        # Encode categorical variables
        categorical_cols = X.select_dtypes(include=['object', 'category']).columns
        for col in categorical_cols:
            if col not in self.label_encoders:
                self.label_encoders[col] = LabelEncoder()
            X[col] = self.label_encoders[col].fit_transform(X[col].astype(str))
        
        # Handle missing values
        X = X.fillna(X.mean())
        
        logger.info(f"Feature shape: {X.shape}, Target shape: {y.shape}")
        return X, y
    
    def train_classification_model(
        self, 
        X: pd.DataFrame, 
        y: pd.Series,
        test_size: float = 0.2,
        random_state: int = 42
    ):
        """Train a classification model"""
        logger.info("Training classification model...")
        self.model_type = 'classification'
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=random_state,
            n_jobs=-1
        )
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        
        logger.info(f"Model Accuracy: {accuracy:.4f}")
        logger.info("\nClassification Report:")
        logger.info(f"\n{classification_report(y_test, y_pred)}")
        
        return {
            'accuracy': accuracy,
            'y_test': y_test,
            'y_pred': y_pred,
            'classification_report': classification_report(y_test, y_pred)
        }
    
    def train_regression_model(
        self,
        X: pd.DataFrame,
        y: pd.Series,
        test_size: float = 0.2,
        random_state: int = 42
    ):
        """Train a regression model"""
        logger.info("Training regression model...")
        self.model_type = 'regression'
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.model = RandomForestRegressor(
            n_estimators=100,
            max_depth=10,
            random_state=random_state,
            n_jobs=-1
        )
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test_scaled)
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        logger.info(f"Model R² Score: {r2:.4f}")
        logger.info(f"RMSE: {rmse:.4f}")
        logger.info(f"MAE: {mae:.4f}")
        
        return {
            'r2_score': r2,
            'rmse': rmse,
            'mae': mae,
            'y_test': y_test,
            'y_pred': y_pred
        }
    
    def get_feature_importance(self, feature_names: list) -> pd.DataFrame:
        """Get feature importance from the trained model"""
        if self.model is None:
            raise ValueError("Model not trained yet")
        
        importances = self.model.feature_importances_
        feature_importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': importances
        }).sort_values('importance', ascending=False)
        
        return feature_importance_df
    
    def save_model(self, model_name: str = "customer_model"):
        """Save trained model to disk"""
        if self.model is None:
            raise ValueError("No model to save")
        
        model_path = MODELS_DIR / f"{model_name}.pkl"
        scaler_path = MODELS_DIR / f"{model_name}_scaler.pkl"
        encoders_path = MODELS_DIR / f"{model_name}_encoders.pkl"
        
        joblib.dump(self.model, model_path)
        joblib.dump(self.scaler, scaler_path)
        joblib.dump(self.label_encoders, encoders_path)
        
        logger.info(f"Model saved to {model_path}")
        logger.info(f"Scaler saved to {scaler_path}")
        logger.info(f"Encoders saved to {encoders_path}")
    
    def load_model(self, model_name: str = "customer_model"):
        """Load trained model from disk"""
        model_path = MODELS_DIR / f"{model_name}.pkl"
        scaler_path = MODELS_DIR / f"{model_name}_scaler.pkl"
        encoders_path = MODELS_DIR / f"{model_name}_encoders.pkl"
        
        self.model = joblib.load(model_path)
        self.scaler = joblib.load(scaler_path)
        self.label_encoders = joblib.load(encoders_path)
        
        logger.info(f"Model loaded from {model_path}")


def run_ml_pipeline():
    """Run the complete ML pipeline"""
    logger.info("=" * 50)
    logger.info("Starting ML Pipeline")
    logger.info("=" * 50)
    
    # Load data from database
    db = DatabaseManager()
    df = db.execute_query("SELECT * FROM customers")
    db.close()
    
    if df.empty:
        logger.error("No data found in database. Please run data pipeline first.")
        return
    
    # Initialize ML pipeline
    ml_pipeline = MLPipeline()
    
    # Example 1: Classification - Predict purchase category
    if 'purchase_category' in df.columns:
        logger.info("\n" + "=" * 50)
        logger.info("Training Classification Model: Purchase Category Prediction")
        logger.info("=" * 50)
        
        # Prepare data
        classification_df = df.copy()
        X, y = ml_pipeline.prepare_features(classification_df, 'purchase_category')
        
        # Train model
        results = ml_pipeline.train_classification_model(X, y)
        
        # Feature importance
        feature_importance = ml_pipeline.get_feature_importance(X.columns)
        logger.info("\nTop 10 Most Important Features:")
        logger.info(feature_importance.head(10))
        
        # Save model
        ml_pipeline.save_model("purchase_category_classifier")
    
    # Example 2: Regression - Predict purchase amount
    if 'purchase_amount' in df.columns:
        logger.info("\n" + "=" * 50)
        logger.info("Training Regression Model: Purchase Amount Prediction")
        logger.info("=" * 50)
        
        # Create a new pipeline instance for regression
        ml_pipeline_reg = MLPipeline()
        
        # Prepare data (exclude purchase_amount from features)
        regression_df = df.copy()
        # Remove purchase_amount related columns for prediction
        cols_to_exclude = ['purchase_amount', 'purchase_amount_normalized', 'purchase_category']
        regression_df = regression_df.drop(columns=[col for col in cols_to_exclude if col in regression_df.columns], errors='ignore')
        
        X, y = ml_pipeline_reg.prepare_features(regression_df, 'purchase_amount')
        
        # Train model
        results = ml_pipeline_reg.train_regression_model(X, y)
        
        # Feature importance
        feature_importance = ml_pipeline_reg.get_feature_importance(X.columns)
        logger.info("\nTop 10 Most Important Features:")
        logger.info(feature_importance.head(10))
        
        # Save model
        ml_pipeline_reg.save_model("purchase_amount_regressor")
    
    logger.info("\n" + "=" * 50)
    logger.info("ML Pipeline Complete")
    logger.info("=" * 50)


if __name__ == "__main__":
    run_ml_pipeline()

