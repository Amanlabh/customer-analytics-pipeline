"""
Generate sample data for the data science project
Creates both structured (CSV) and unstructured (JSON) data
"""
import pandas as pd
import json
import random
from datetime import datetime, timedelta
from pathlib import Path
from config import RAW_DATA_DIR

# Set random seed for reproducibility
random.seed(42)

def generate_customer_data(num_customers: int = 100) -> pd.DataFrame:
    """Generate sample customer data (structured)"""
    print(f"Generating {num_customers} customer records...")
    
    first_names = ['John', 'Jane', 'Michael', 'Emily', 'David', 'Sarah', 'Robert', 'Jessica', 
                   'William', 'Ashley', 'James', 'Amanda', 'Richard', 'Melissa', 'Joseph', 'Deborah']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis',
                  'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Wilson', 'Anderson', 'Thomas', 'Taylor']
    cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 
              'San Antonio', 'San Diego', 'Dallas', 'San Jose']
    countries = ['USA', 'Canada', 'UK', 'Australia', 'Germany']
    
    data = []
    for i in range(1, num_customers + 1):
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        name = f"{first_name} {last_name}"
        email = f"{first_name.lower()}.{last_name.lower()}@example.com"
        age = random.randint(18, 75)
        city = random.choice(cities)
        country = random.choice(countries)
        
        # Generate registration date (within last 2 years)
        days_ago = random.randint(0, 730)
        registration_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        
        # Generate purchase data
        purchase_count = random.randint(1, 20)
        purchase_amount = round(random.uniform(10, 500), 2)
        
        data.append({
            'customer_id': i,
            'name': name,
            'email': email,
            'age': age,
            'city': city,
            'country': country,
            'registration_date': registration_date,
            'purchase_amount': purchase_amount,
            'purchase_count': purchase_count
        })
    
    df = pd.DataFrame(data)
    return df

def generate_review_data(num_reviews: int = 50, num_customers: int = 100) -> list:
    """Generate sample customer review data (unstructured JSON)"""
    print(f"Generating {num_reviews} review records...")
    
    review_templates = [
        "Great product! Very satisfied with my purchase.",
        "Excellent quality and fast shipping. Highly recommend!",
        "The product met my expectations. Good value for money.",
        "Not as described. Had some issues with the quality.",
        "Amazing experience! Will definitely buy again.",
        "Average product. Nothing special but it works.",
        "Poor customer service. Product arrived damaged.",
        "Love it! Exceeded my expectations completely.",
        "Decent product for the price. Could be better though.",
        "Outstanding quality! Best purchase I've made this year."
    ]
    
    sentiments = ['positive', 'negative', 'neutral']
    
    reviews = []
    for i in range(num_reviews):
        customer_id = random.randint(1, num_customers)
        review_text = random.choice(review_templates)
        rating = random.randint(1, 5)
        
        # Determine sentiment based on rating
        if rating >= 4:
            sentiment = 'positive'
        elif rating <= 2:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        days_ago = random.randint(0, 180)
        review_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        
        reviews.append({
            'customer_id': customer_id,
            'review_text': review_text,
            'rating': rating,
            'review_date': review_date,
            'sentiment': sentiment
        })
    
    return reviews

def main():
    """Generate and save sample data"""
    print("=" * 50)
    print("Generating Sample Data")
    print("=" * 50)
    
    # Generate structured data
    customers_df = generate_customer_data(100)
    csv_path = RAW_DATA_DIR / "customers.csv"
    customers_df.to_csv(csv_path, index=False)
    print(f"\n✓ Saved customer data to {csv_path}")
    print(f"  Shape: {customers_df.shape}")
    
    # Generate unstructured data
    reviews = generate_review_data(50, 100)
    json_path = RAW_DATA_DIR / "customer_reviews.json"
    with open(json_path, 'w') as f:
        json.dump(reviews, f, indent=2)
    print(f"\n✓ Saved review data to {json_path}")
    print(f"  Records: {len(reviews)}")
    
    print("\n" + "=" * 50)
    print("Sample Data Generation Complete!")
    print("=" * 50)
    print("\nYou can now run the data pipeline to process this data.")

if __name__ == "__main__":
    main()

