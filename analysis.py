"""
Analysis Module
This module contains functions for business metrics analysis.
"""

import pandas as pd
import numpy as np

def calculate_clv(df, customer_id_col='customer_id', revenue_col='revenue'):
    """
    Calculate Customer Lifetime Value (CLV)
    
    Parameters:
    df (pd.DataFrame): Transaction dataframe
    customer_id_col (str): Column name for customer ID
    revenue_col (str): Column name for revenue
    
    Returns:
    pd.DataFrame: Dataframe with CLV per customer
    """
    clv = df.groupby(customer_id_col)[revenue_col].sum().reset_index()
    clv.columns = [customer_id_col, 'CLV']
    
    return clv

def calculate_churn_rate(df, date_column='date', customer_id_col='customer_id', period='M'):
    """
    Calculate customer churn rate
    
    Parameters:
    df (pd.DataFrame): Transaction dataframe
    date_column (str): Column name for date
    customer_id_col (str): Column name for customer ID
    period (str): Time period for analysis ('M' for month, 'Q' for quarter)
    
    Returns:
    pd.DataFrame: Dataframe with churn rates by period
    """
    df_copy = df.copy()
    df_copy['period'] = df_copy[date_column].dt.to_period(period)
    
    # Get unique customers per period
    active_customers = df_copy.groupby('period')[customer_id_col].nunique()
    
    # Calculate churn rate
    churn_rate = []
    periods = active_customers.index[1:]
    
    for i in range(1, len(active_customers)):
        prev_customers = active_customers.iloc[i-1]
        curr_customers = active_customers.iloc[i]
        churned = max(0, prev_customers - curr_customers)
        churn = (churned / prev_customers * 100) if prev_customers > 0 else 0
        churn_rate.append({'period': str(periods[i-1]), 'churn_rate': churn})
    
    return pd.DataFrame(churn_rate)

def calculate_retention_rate(df, date_column='date', customer_id_col='customer_id'):
    """
    Calculate customer retention rate by cohort
    
    Parameters:
    df (pd.DataFrame): Transaction dataframe
    date_column (str): Column name for date
    customer_id_col (str): Column name for customer ID
    
    Returns:
    pd.DataFrame: Retention rates by cohort
    """
    df_copy = df.copy()
    df_copy['order_month'] = df_copy[date_column].dt.to_period('M')
    
    # Get first purchase month for each customer
    df_copy['cohort'] = df_copy.groupby(customer_id_col)['order_month'].transform('min')
    
    # Create cohort analysis
    cohort_data = df_copy.groupby(['cohort', 'order_month'])[customer_id_col].nunique().reset_index()
    cohort_data.columns = ['cohort', 'order_month', 'customers']
    
    # Calculate periods
    cohort_data['period_number'] = (cohort_data['order_month'] - cohort_data['cohort']).apply(lambda x: x.n)
    
    # Pivot for retention matrix
    retention_matrix = cohort_data.pivot_table(
        index='cohort',
        columns='period_number',
        values='customers'
    )
    
    # Calculate retention percentages
    cohort_sizes = retention_matrix.iloc[:, 0]
    retention_pct = retention_matrix.divide(cohort_sizes, axis=0) * 100
    
    return retention_pct

def calculate_mrr(df, date_column='date', revenue_col='revenue'):
    """
    Calculate Monthly Recurring Revenue (MRR)
    
    Parameters:
    df (pd.DataFrame): Transaction dataframe
    date_column (str): Column name for date
    revenue_col (str): Column name for revenue
    
    Returns:
    pd.DataFrame: MRR by month
    """
    df_copy = df.copy()
    df_copy['year_month'] = df_copy[date_column].dt.to_period('M')
    
    mrr = df_copy.groupby('year_month')[revenue_col].sum().reset_index()
    mrr.columns = ['month', 'MRR']
    mrr['month'] = mrr['month'].astype(str)
    
    return mrr

def identify_top_products(df, product_col='product_name', revenue_col='revenue', top_n=10):
    """
    Identify top performing products
    
    Parameters:
    df (pd.DataFrame): Sales dataframe
    product_col (str): Column name for product
    revenue_col (str): Column name for revenue
    top_n (int): Number of top products to return
    
    Returns:
    pd.DataFrame: Top products by revenue
    """
    top_products = df.groupby(product_col)[revenue_col].agg([
        ('total_revenue', 'sum'),
        ('transactions', 'count'),
        ('avg_transaction', 'mean')
    ]).reset_index()
    
    top_products = top_products.sort_values('total_revenue', ascending=False).head(top_n)
    
    return top_products

def analyze_seasonality(df, date_column='date', revenue_col='revenue'):
    """
    Analyze seasonal patterns in revenue
    
    Parameters:
    df (pd.DataFrame): Transaction dataframe
    date_column (str): Column name for date
    revenue_col (str): Column name for revenue
    
    Returns:
    pd.DataFrame: Revenue statistics by month and quarter
    """
    df_copy = df.copy()
    df_copy['month'] = df_copy[date_column].dt.month
    df_copy['quarter'] = df_copy[date_column].dt.quarter
    
    monthly_avg = df_copy.groupby('month')[revenue_col].mean().reset_index()
    monthly_avg.columns = ['month', 'avg_revenue']
    
    quarterly_avg = df_copy.groupby('quarter')[revenue_col].mean().reset_index()
    quarterly_avg.columns = ['quarter', 'avg_revenue']
    
    return {'monthly': monthly_avg, 'quarterly': quarterly_avg}

if __name__ == "__main__":
    print("Analysis module loaded successfully!")
    print("Available functions:")
    print("- calculate_clv()")
    print("- calculate_churn_rate()")
    print("- calculate_retention_rate()")
    print("- calculate_mrr()")
    print("- identify_top_products()")
    print("- analyze_seasonality()")
