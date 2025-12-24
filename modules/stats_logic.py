import pandas as pd
import numpy as np
import scipy.stats as stats
import statsmodels.api as sm

def calculate_kpis(df):
    """Calculates top-level metrics for the dashboard."""
    total = len(df)
    avg_music = df['Music_Freq'].mean()
    avg_movie = df['Movie_Freq'].mean()
    return total, avg_music, avg_movie

def run_correlation(df, var_x, var_y):
    """Calculates Pearson Correlation and P-value."""
    correlation, p_value = stats.pearsonr(df[var_x], df[var_y])
    return correlation, p_value

def calculate_knowledge_score(df):
    """Calculates total doctrinal score based on True/False answers."""
    # Maps True to 1 and False to 0 for the two questions we defined
    return df['Doc_Trinity'].astype(int) + df['Doc_Salv'].astype(int)
def calculate_descriptive_stats(df, column):
    """Calculates Mean and Standard Deviation for a specific column."""
    mean = df[column].mean()
    std_dev = df[column].std()
    return mean, std_dev

def run_regression_analysis(df, x_col, y_col):
    """
    Performs Simple Linear Regression to determine predictive influence.
    Returns: Slope (Coefficient), R-squared, and P-value.
    """
    X = sm.add_constant(df[x_col]) # Adds an intercept
    model = sm.OLS(df[y_col], X).fit()
    
    return {
        "coef": model.params[x_col],
        "r_squared": model.rsquared,
        "p_value": model.pvalues[x_col]
    }

def process_knowledge_scores(df):
    """
    Implements the Binary Scoring Algorithm:
    Correct (Orthodox) = 1, Incorrect = 0.
    Based on Section C of the questionnaire.
    """
    # Define correct answers (B is usually the orthodox theological answer)
    df['Know_Q1_Score'] = (df['Know_Q1'] == 'B').astype(int)
    df['Know_Q2_Score'] = (df['Know_Q2'] == 'B').astype(int)
    df['Know_Q3_Score'] = (df['Know_Q3'] == 'B').astype(int)
    
    df['Total_Knowledge_Score'] = df['Know_Q1_Score'] + df['Know_Q2_Score'] + df['Know_Q3_Score']
    return df

