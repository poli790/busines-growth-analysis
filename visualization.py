"""
Visualization Module
This module contains functions for creating business analytics visualizations.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def plot_revenue_trend(df, date_column='date', revenue_column='revenue', title='Revenue Trend Over Time'):
    """
    Plot revenue trend over time
    
    Parameters:
    df (pd.DataFrame): Dataframe with date and revenue columns
    date_column (str): Name of date column
    revenue_column (str): Name of revenue column
    title (str): Plot title
    
    Returns:
    matplotlib.figure.Figure: The created figure
    """
    fig, ax = plt.subplots(figsize=(14, 6))
    
    df_sorted = df.sort_values(date_column)
    ax.plot(df_sorted[date_column], df_sorted[revenue_column], linewidth=2, color='#2E86AB')
    
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Revenue ($)', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig

def plot_customer_segmentation(df, segment_column='customer_segment', title='Customer Distribution by Segment'):
    """
    Create pie chart for customer segmentation
    
    Parameters:
    df (pd.DataFrame): Dataframe with customer segments
    segment_column (str): Name of segment column
    title (str): Plot title
    
    Returns:
    matplotlib.figure.Figure: The created figure
    """
    fig, ax = plt.subplots(figsize=(10, 8))
    
    segment_counts = df[segment_column].value_counts()
    colors = ['#06D6A0', '#118AB2', '#EF476F']
    
    wedges, texts, autotexts = ax.pie(
        segment_counts, 
        labels=segment_counts.index,
        autopct='%1.1f%%',
        startangle=90,
        colors=colors
    )
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(12)
        autotext.set_fontweight('bold')
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    return fig

def plot_cohort_retention(retention_df, title='Customer Retention Cohort Analysis'):
    """
    Create heatmap for cohort retention analysis
    
    Parameters:
    retention_df (pd.DataFrame): Retention matrix dataframe
    title (str): Plot title
    
    Returns:
    matplotlib.figure.Figure: The created figure
    """
    fig, ax = plt.subplots(figsize=(14, 8))
    
    sns.heatmap(
        retention_df,
        annot=True,
        fmt='.0f',
        cmap='RdYlGn',
        ax=ax,
        cbar_kws={'label': 'Retention Rate (%)'}
    )
    
    ax.set_xlabel('Period Number', fontsize=12)
    ax.set_ylabel('Cohort', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    return fig

def plot_top_products(df, product_column='product_name', revenue_column='total_revenue', top_n=10):
    """
    Create horizontal bar chart for top products
    
    Parameters:
    df (pd.DataFrame): Dataframe with product and revenue data
    product_column (str): Name of product column
    revenue_column (str): Name of revenue column
    top_n (int): Number of top products to display
    
    Returns:
    matplotlib.figure.Figure: The created figure
    """
    fig, ax = plt.subplots(figsize=(12, 8))
    
    top_products = df.nlargest(top_n, revenue_column)
    
    bars = ax.barh(top_products[product_column], top_products[revenue_column], color='#06D6A0')
    
    ax.set_xlabel('Total Revenue ($)', fontsize=12)
    ax.set_ylabel('Product', fontsize=12)
    ax.set_title(f'Top {top_n} Products by Revenue', fontsize=14, fontweight='bold')
    ax.grid(axis='x', alpha=0.3)
    
    # Add value labels
    for i, bar in enumerate(bars):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2, 
                f'${width:,.0f}', 
                ha='left', va='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    return fig

def plot_mrr_growth(df, month_column='month', mrr_column='MRR', title='Monthly Recurring Revenue Growth'):
    """
    Plot MRR growth with bar chart
    
    Parameters:
    df (pd.DataFrame): Dataframe with month and MRR data
    month_column (str): Name of month column
    mrr_column (str): Name of MRR column
    title (str): Plot title
    
    Returns:
    matplotlib.figure.Figure: The created figure
    """
    fig, ax = plt.subplots(figsize=(14, 6))
    
    bars = ax.bar(df[month_column], df[mrr_column], color='#118AB2', alpha=0.8)
    
    # Add trend line
    x_numeric = range(len(df))
    z = np.polyfit(x_numeric, df[mrr_column], 1)
    p = np.poly1d(z)
    ax.plot(df[month_column], p(x_numeric), "r--", linewidth=2, label='Trend')
    
    ax.set_xlabel('Month', fontsize=12)
    ax.set_ylabel('MRR ($)', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    return fig

def create_interactive_dashboard(df, date_column='date', revenue_column='revenue'):
    """
    Create interactive Plotly dashboard
    
    Parameters:
    df (pd.DataFrame): Dataframe with time series data
    date_column (str): Name of date column
    revenue_column (str): Name of revenue column
    
    Returns:
    plotly.graph_objects.Figure: Interactive figure
    """
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df[date_column],
        y=df[revenue_column],
        mode='lines+markers',
        name='Revenue',
        line=dict(color='#2E86AB', width=2),
        marker=dict(size=6)
    ))
    
    fig.update_layout(
        title='Interactive Revenue Dashboard',
        xaxis_title='Date',
        yaxis_title='Revenue ($)',
        hovermode='x unified',
        template='plotly_white',
        height=500
    )
    
    return fig

def plot_seasonal_analysis(monthly_data, quarterly_data):
    """
    Create seasonal analysis visualization
    
    Parameters:
    monthly_data (pd.DataFrame): Monthly revenue statistics
    quarterly_data (pd.DataFrame): Quarterly revenue statistics
    
    Returns:
    matplotlib.figure.Figure: The created figure
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Monthly seasonality
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    ax1.bar(monthly_data['month'], monthly_data['avg_revenue'], 
            color='#06D6A0', alpha=0.8)
    ax1.set_xlabel('Month', fontsize=12)
    ax1.set_ylabel('Average Revenue ($)', fontsize=12)
    ax1.set_title('Average Revenue by Month', fontsize=14, fontweight='bold')
    ax1.set_xticks(range(1, 13))
    ax1.set_xticklabels(month_names)
    ax1.grid(axis='y', alpha=0.3)
    
    # Quarterly seasonality
    ax2.bar(['Q1', 'Q2', 'Q3', 'Q4'], quarterly_data['avg_revenue'], 
            color='#118AB2', alpha=0.8)
    ax2.set_xlabel('Quarter', fontsize=12)
    ax2.set_ylabel('Average Revenue ($)', fontsize=12)
    ax2.set_title('Average Revenue by Quarter', fontsize=14, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    return fig

if __name__ == "__main__":
    print("Visualization module loaded successfully!")
    print("Available functions:")
    print("- plot_revenue_trend()")
    print("- plot_customer_segmentation()")
    print("- plot_cohort_retention()")
    print("- plot_top_products()")
    print("- plot_mrr_growth()")
    print("- create_interactive_dashboard()")
    print("- plot_seasonal_analysis()")
