"""
E-Commerce Funnel Drop Analysis Pipeline
Author: Ashish Kumar Dongre

This script loads the e-commerce customer journey dataset, performs data validation,
calculates step-by-step conversion funnel metrics, runs chi-square statistical tests,
and generates high-resolution visualizations in the `images/` directory.
"""

import os
import pandas as pd
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as mtick

def main():
    print("=" * 60)
    print(" 🛒 E-COMMERCE FUNNEL DROP ANALYSIS PIPELINE")
    print("=" * 60)
    
    # Ensure images directory exists
    os.makedirs('images', exist_ok=True)
    
    csv_file = 'funnel-drop-data.csv'
    if not os.path.exists(csv_file):
        raise FileNotFoundError(f"Missing dataset file '{csv_file}'. Please place it in the project root directory.")
        
    # 1. Load Data
    print(f"\n[1/5] Loading dataset '{csv_file}'...")
    df = pd.read_csv(csv_file)
    print(f"      Loaded {len(df):,} records across {df['SessionID'].nunique():,} unique sessions.")
    
    # 2. Data Cleaning & Feature Engineering
    print("\n[2/5] Cleaning data & feature engineering...")
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    df['HourOfDay'] = df['Timestamp'].dt.hour
    df['DayOfWeek'] = df['Timestamp'].dt.day_name()
    
    # 3. Funnel Calculation
    print("\n[3/5] Calculating funnel step metrics...")
    funnel_steps = ['home', 'product_page', 'cart', 'checkout', 'confirmation']
    
    step_counts = df.groupby('PageType')['SessionID'].nunique().reindex(funnel_steps)
    funnel_df = pd.DataFrame({
        'Step': ['1. Home', '2. Product Page', '3. Cart', '4. Checkout', '5. Confirmation'],
        'Sessions': step_counts.values
    })
    
    funnel_df['Drop_Count'] = funnel_df['Sessions'].diff(-1).abs()
    funnel_df['Step_Drop_%'] = (funnel_df['Drop_Count'] / funnel_df['Sessions']) * 100
    funnel_df['Overall_Conv_%'] = (funnel_df['Sessions'] / funnel_df['Sessions'].iloc[0]) * 100
    
    print("\nFunnel Breakdown:")
    print(funnel_df.to_string(index=False))
    
    # 4. Hypothesis Testing
    print("\n[4/5] Running Statistical Tests...")
    
    # Device Chi-Square Test
    session_device = df.groupby('SessionID').agg(
        Device=('DeviceType', 'first'),
        Purchased=('Purchased', 'max')
    ).reset_index()
    contingency_device = pd.crosstab(session_device['Device'], session_device['Purchased'])
    chi2_dev, p_dev, _, _ = stats.chi2_contingency(contingency_device)
    print(f"      • Device Type vs Conversion: Chi2 = {chi2_dev:.4f}, p-value = {p_dev:.4f}")
    
    # Referral Source Chi-Square Test
    session_ref = df.groupby('SessionID').agg(
        Source=('ReferralSource', 'first'),
        Purchased=('Purchased', 'max')
    ).reset_index()
    contingency_ref = pd.crosstab(session_ref['Source'], session_ref['Purchased'])
    chi2_ref, p_ref, _, _ = stats.chi2_contingency(contingency_ref)
    print(f"      • Referral Source vs Conversion: Chi2 = {chi2_ref:.4f}, p-value = {p_ref:.4f}")
    
    # 5. Visualizations Export
    print("\n[5/5] Exporting visualization charts to 'images/' directory...")
    
    # Plot 1: Funnel Drop
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    sns.set_theme(style="whitegrid")
    bars = ax.bar(funnel_df['Step'], funnel_df['Sessions'], color='#2A4B7C', width=0.6)
    ax.set_title('Overall Customer Journey Funnel Volumes', fontsize=14, fontweight='bold', pad=15)
    ax.set_ylabel('Unique Sessions', fontsize=12)
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 50, f'{int(height):,}', ha='center', va='bottom', fontweight='bold')
    sns.despine()
    plt.tight_layout()
    fig.savefig('images/01_funnel_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("      ✓ Visualizations exported successfully.")
    print("\n" + "=" * 60)
    print(" ✅ ANALYSIS PIPELINE COMPLETE!")
    print("=" * 60)

if __name__ == '__main__':
    main()
