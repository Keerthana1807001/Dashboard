import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

import os

def generate_data():
    if not os.path.exists('data'):
        os.makedirs('data')
    cities = {
        'New Delhi': [28.6139, 77.2090],
        'Mumbai': [19.0760, 72.8777],
        'Bengaluru': [12.9716, 77.5946],
        'Hyderabad': [17.3850, 78.4867],
        'Ahmedabad': [23.0225, 72.5714],
        'Chennai': [13.0827, 80.2707],
        'Kolkata': [22.5726, 88.3639],
        'Pune': [18.5204, 73.8567],
        'Jaipur': [26.9124, 75.7873],
        'Lucknow': [26.8467, 80.9462]
    }
    
    models = ['iPhone SE', 'OnePlus Nord', 'Galaxy Note 20']
    payment_methods = ['UPI', 'Debit Card', 'Cash', 'Credit Card']
    
    data = []
    start_date = datetime(2024, 1, 1)
    
    # Aim for ~4000 transactions per month (Total ~48,000 for the year)
    # Total Quantity ~769K per month -> ~200 per transaction
    # Average Sale ~40K per month
    
    for i in range(50000): 
        date = start_date + timedelta(days=random.randint(0, 365))
        city = random.choice(list(cities.keys()))
        model = random.choice(models)
        payment = random.choice(payment_methods)
        
        # Scaling to match image target: ~769K total monthly qty
        # 50k samples / 12 months = 4166 per month. 769000 / 4166 = ~184 avg.
        quantity = random.randint(160, 210) 
        sales = random.randint(35000, 45000) 
        rating = random.randint(1, 5)
        
        data.append({
            'Date': date,
            'Month': date.strftime('%B'),
            'DayName': date.strftime('%A'),
            'City': city,
            'Lat': cities[city][0],
            'Lon': cities[city][1],
            'MobileModel': model,
            'PaymentMethod': payment,
            'Quantity': quantity,
            'Sales': sales,
            'Rating': rating,
            'TransactionID': f'TXN{10000 + i}'
        })
        
    df = pd.DataFrame(data)
    df.to_csv('data/sales_data.csv', index=False)
    print("Data generated successfully at data/sales_data.csv")

if __name__ == "__main__":
    generate_data()
