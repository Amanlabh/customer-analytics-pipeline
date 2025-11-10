# Data Science Project: Customer Analytics Pipeline

A comprehensive data science project demonstrating end-to-end data pipeline development, SQL database operations, and machine learning model training.

## 🎯 Project Overview

This project showcases:
- **Data Ingestion**: Handling both structured (CSV) and unstructured (JSON) data
- **Data Cleaning**: Removing duplicates, handling missing values, outlier detection
- **Data Transformation**: Feature engineering, encoding, normalization
- **SQL Database**: Schema design, data storage, and analytical queries
- **Machine Learning**: Classification and regression models using scikit-learn

## 📁 Project Structure

```
data science/
├── config.py                 # Configuration and paths
├── data_pipeline.py          # Data ingestion, cleaning, transformation
├── database_setup.py         # SQL database operations
├── ml_pipeline.py            # Machine learning pipeline
├── generate_sample_data.py   # Sample data generator
├── main.py                   # Main orchestration script
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── data/
│   ├── raw/                  # Raw input data
│   └── processed/            # Cleaned and transformed data
├── database/
│   └── customer_analytics.db # SQLite database
└── models/                   # Trained ML models
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Project

1. **Run the complete pipeline**:
   ```bash
   python main.py
   ```

   This will:
   - Generate sample data (if not exists)
   - Ingest and clean the data
   - Transform and merge structured/unstructured data
   - Store data in SQLite database
   - Run SQL analytics queries
   - Train ML models (classification & regression)

2. **Run individual components**:

   ```bash
   # Generate sample data only
   python generate_sample_data.py
   
   # Run data pipeline only
   python data_pipeline.py
   
   # Setup database and run SQL queries
   python database_setup.py
   
   # Train ML models
   python ml_pipeline.py
   ```

## 📊 What This Project Demonstrates

### 1. Data Pipeline (`data_pipeline.py`)

**Data Ingestion**:
- CSV file reading (structured data)
- JSON file reading (unstructured data)
- Text file reading

**Data Cleaning**:
- Duplicate removal
- Missing value imputation (median for numeric, mode for categorical)
- Outlier detection and removal using IQR method

**Data Transformation**:
- Feature engineering (age groups, purchase categories)
- Categorical encoding
- Data normalization
- Merging structured and unstructured data

### 2. SQL Database (`database_setup.py`)

**Database Schema**:
- `customers` table: Customer demographics and purchase data
- `customer_reviews` table: Unstructured review data
- `customer_analytics` table: Aggregated metrics
- Indexes for query optimization

**SQL Operations**:
- Customer statistics (counts, averages, totals)
- Purchase analysis by category
- Age group analysis
- Top customers queries
- Customer reviews summary with joins

### 3. Machine Learning (`ml_pipeline.py`)

**Models Trained**:
1. **Classification Model**: Predicts purchase category (Low/Medium/High/Very High)
   - Uses Random Forest Classifier
   - Evaluates with accuracy and classification report

2. **Regression Model**: Predicts purchase amount
   - Uses Random Forest Regressor
   - Evaluates with R², RMSE, and MAE

**Features**:
- Feature importance analysis
- Model persistence (save/load)
- Train-test split with proper scaling

## 🔍 Key Concepts Demonstrated

### Data Engineering
- **ETL Pipeline**: Extract, Transform, Load operations
- **Data Quality**: Cleaning and validation
- **Data Integration**: Combining multiple data sources

### SQL
- **Schema Design**: Normalized database structure
- **Query Optimization**: Indexes and efficient queries
- **Analytics**: Aggregations, joins, and grouping

### Machine Learning
- **Feature Engineering**: Creating meaningful features
- **Model Training**: Supervised learning (classification & regression)
- **Model Evaluation**: Metrics and performance assessment
- **Model Persistence**: Saving and loading trained models

## 📈 Sample Outputs

### SQL Analytics
- Total customers, average age, total revenue
- Purchase distribution by category
- Customer segmentation by age group
- Top customers by purchase amount

### ML Model Performance
- Classification accuracy for purchase category prediction
- Regression R² score for purchase amount prediction
- Feature importance rankings

## 🛠️ Technologies Used

- **Python 3.8+**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **SQLAlchemy**: Database ORM
- **SQLite**: Lightweight database
- **scikit-learn**: Machine learning framework
- **Matplotlib/Seaborn**: Data visualization (ready for use)

## 📝 Customization

### Adding Your Own Data

1. Place CSV files in `data/raw/` directory
2. Place JSON files in `data/raw/` directory
3. Modify `data_pipeline.py` to match your data schema
4. Update `database_setup.py` schema if needed
5. Adjust `ml_pipeline.py` for your target variables

### Extending the Pipeline

- **Add more data sources**: APIs, databases, web scraping
- **Advanced ML models**: Neural networks, XGBoost, etc.
- **Data visualization**: Create charts and dashboards
- **Deployment**: Containerize with Docker, deploy to cloud

## 🎓 Learning Outcomes

After completing this project, you'll understand:

1. ✅ How to build robust data pipelines
2. ✅ Data cleaning and transformation techniques
3. ✅ SQL database design and querying
4. ✅ Machine learning model development
5. ✅ End-to-end data science workflow

## 📚 Next Steps

- Add data visualization (matplotlib/seaborn)
- Implement more advanced ML models
- Add data validation and testing
- Create a web dashboard (Flask/Streamlit)
- Deploy to cloud (AWS, GCP, Azure)
- Add logging and monitoring
- Implement CI/CD pipeline

## 🤝 Contributing

Feel free to extend this project with:
- Additional data sources
- More sophisticated ML models
- Data visualization dashboards
- API endpoints
- Cloud deployment configurations

## 📄 License

This is an educational project. Feel free to use and modify as needed.

---

**Happy Learning! 🚀**

