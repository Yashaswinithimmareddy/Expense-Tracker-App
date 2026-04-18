import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_synthetic_data(num_records=500, output_path="../data/expenses.csv"):
    """
    Generate a synthetic dataset for the Expense Tracker App.
    Creates records with dates, categories, amounts, and payment methods.
    """
    print(f"Generating {num_records} synthetic expense records...")
    
    # 1. Define Categories and Payment Methods
    categories = ['Food & Dining', 'Rent & Utilities', 'Transportation', 'Entertainment', 'Shopping', 'Healthcare', 'Education']
    payment_methods = ['Credit Card', 'Debit Card', 'Cash', 'UPI', 'Net Banking']
    
    # Probabilities for a realistic distribution
    cat_probs = [0.30, 0.25, 0.15, 0.10, 0.10, 0.05, 0.05]
    pay_probs = [0.40, 0.20, 0.10, 0.25, 0.05]
    
    # Generate dates over the last 12 months
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    dates = pd.to_datetime(np.random.choice(pd.date_range(start_date, end_date), num_records))
    
    # Generate random categories and payment methods based on probabilities
    chosen_categories = np.random.choice(categories, num_records, p=cat_probs)
    chosen_payments = np.random.choice(payment_methods, num_records, p=pay_probs)
    
    # Generate realistic amounts based on category
    amounts = []
    names = []
    
    food_names = ['Starbucks', 'McDonalds', 'Swiggy', 'Zomato', 'Local Grocery', 'Supermarket']
    rent_names = ['Monthly Rent', 'Electricity Bill', 'Water Bill', 'Internet Bill']
    transport_names = ['Uber', 'Ola', 'Fuel Station', 'Metro Card', 'Train Ticket']
    entertainment_names = ['Netflix', 'Spotify', 'Movie Theater', 'Gaming', 'Concert']
    shopping_names = ['Amazon', 'Flipkart', 'Zara', 'H&M', 'Myntra']
    health_names = ['Pharmacy', 'Doctor Visit', 'Gym Membership', 'Health Insurance']
    education_names = ['Udemy Course', 'Coursera', 'College Fee', 'Books']
    
    for cat in chosen_categories:
        if cat == 'Food & Dining':
            amounts.append(round(np.random.uniform(5, 150), 2))
            names.append(np.random.choice(food_names))
        elif cat == 'Rent & Utilities':
            amounts.append(round(np.random.uniform(50, 1500), 2))
            names.append(np.random.choice(rent_names))
        elif cat == 'Transportation':
            amounts.append(round(np.random.uniform(10, 100), 2))
            names.append(np.random.choice(transport_names))
        elif cat == 'Entertainment':
            amounts.append(round(np.random.uniform(10, 200), 2))
            names.append(np.random.choice(entertainment_names))
        elif cat == 'Shopping':
            amounts.append(round(np.random.uniform(20, 500), 2))
            names.append(np.random.choice(shopping_names))
        elif cat == 'Healthcare':
            amounts.append(round(np.random.uniform(15, 300), 2))
            names.append(np.random.choice(health_names))
        elif cat == 'Education':
            amounts.append(round(np.random.uniform(20, 800), 2))
            names.append(np.random.choice(education_names))
            
    # Introduce some missing/messy data to demonstrate Data Cleaning phase (Phase 3)
    # We will randomly make 2% of amounts NaN
    mask = np.random.rand(len(amounts)) < 0.02
    amounts = np.array(amounts)
    amounts[mask] = np.nan
    
    # Create the DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Expense_Name': names,
        'Category': chosen_categories,
        'Payment_Method': chosen_payments,
        'Amount_USD': amounts
    })
    
    # Sort by date
    df = df.sort_values(by='Date').reset_index(drop=True)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save to CSV
    df.to_csv(output_path, index=False)
    print(f"Dataset successfully saved to: {output_path}")
    print("Data Highlights (Needs Cleaning):")
    print(df.head())
    print("\nMissing Values:")
    print(df.isnull().sum())
    
if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(os.path.dirname(current_dir), 'data')
    output_file = os.path.join(data_dir, 'expenses.csv')
    generate_synthetic_data(num_records=1000, output_path=output_file)
