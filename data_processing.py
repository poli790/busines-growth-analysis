"""
Data Processing Module
This module contains functions for cleaning and preprocessing business data.
"""

import pandas as pd
import numpy as np
from datetime import datetime

def load_sales_data(filepath):
    """
    Load sales data from CSV file
    
    Parameters:
    filepath (str): Path to the CSV file
    
    Returns:
    pd.DataFrame: Loaded dataframe
    """
    df = pd.read_csv(filepath)
    return df

def clean_sales_data(df):
    """
    Clean and preprocess sales data
    
    Parameters:
    df (pd.DataFrame): Raw sales dataframe
    
    Returns:
    pd.DataFrame: Cleaned dataframe
    """
    # Make a copy to avoid modifying original
    df_clean = df.copy()
    
    # Convert date columns to datetime
    if 'date' in df_clean.columns:
        df_clean['date'] = pd.to_datetime(df_clean['date'])
    
    # Remove duplicates
    df_clean = df_clean.drop_duplicates()
    
    # Handle missing values
    df_clean = df_clean.dropna(subset=['revenue', 'customer_id'])
    
    # Remove negative values from revenue
    df_clean = df_clean[df_clean['revenue'] >= 0]
    
    return df_clean

def calculate_growth_rate(df, date_column='date', value_column='revenue'):
    """
    Calculate period-over-period growth rate
    
    Parameters:
    df (pd.DataFrame): Dataframe with time series data
    date_column (str): Name of date column
    value_column (str): Name of value column to calculate growth for
    
    Returns:
    pd.DataFrame: Dataframe with growth rate column added
    """
    df = df.sort_values(date_column)
    df['growth_rate'] = df[value_column].pct_change() * 100
    
    return df

def segment_customers(df, revenue_column='total_revenue'):
    """
    Segment customers based on revenue
    
    Parameters:
    df (pd.DataFrame): Customer dataframe with revenue data
    revenue_column (str): Column name for revenue
    
    Returns:
    pd.DataFrame: Dataframe with customer segment column added
    """
    # Calculate percentiles
    high_threshold = df[revenue_column].quantile(0.80)
    medium_threshold = df[revenue_column].quantile(0.40)
    
    # Create segments
    def assign_segment(revenue):
        if revenue >= high_threshold:
            return 'High-Value'
        elif revenue >= medium_threshold:
            return 'Regular'
        else:
            return 'Occasional'
    
    df['customer_segment'] = df[revenue_column].apply(assign_segment)
    
    return df

def aggregate_monthly_metrics(df, date_column='date', metric_columns=['revenue']):
    """
    Aggregate metrics by month
    
    Parameters:
    df (pd.DataFrame): Transaction dataframe
    date_column (str): Name of date column
    metric_columns (list): List of columns to aggregate
    
    Returns:
    pd.DataFrame: Monthly aggregated dataframe
    """
    df_copy = df.copy()
    df_copy['year_month'] = df_copy[date_column].dt.to_period('M')
    
    monthly_data = df_copy.groupby('year_month')[metric_columns].sum().reset_index()
    monthly_data['year_month'] = monthly_data['year_month'].astype(str)
    
    return monthly_data

if __name__ == "__main__":
    # Example usage
    print("Data processing module loaded successfully!")
    print("Available functions:")
    print("- load_sales_data()")
    print("- clean_sales_data()")
    print("- calculate_growth_rate()")
    print("- segment_customers()")
    print("- aggregate_monthly_metrics()")
