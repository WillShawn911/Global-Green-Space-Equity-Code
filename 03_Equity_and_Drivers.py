"""
Phase 3: Equity Quantification and Driver Attribution
This script calculates the population-weighted Gini coefficient 
and trains a Random Forest model with SHAP explanations.
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import shap
import matplotlib.pyplot as plt

def calculate_population_weighted_gini(accessibility_array, population_array):
    """
    Calculate the population-weighted Gini coefficient.
    Formula: G = 1 - Sum( (Xi - Xi-1) * (Yi + Yi-1) )
    """
    # Sort arrays by accessibility score
    sorted_indices = np.argsort(accessibility_array)
    acc_sorted = accessibility_array[sorted_indices]
    pop_sorted = population_array[sorted_indices]
    
    # Cumulative proportions
    cum_pop = np.cumsum(pop_sorted) / np.sum(pop_sorted)
    
    # Total green space access (score * pop)
    total_acc = acc_sorted * pop_sorted
    cum_acc = np.cumsum(total_acc) / np.sum(total_acc)
    
    # Insert 0 at the beginning for proper integration
    cum_pop = np.insert(cum_pop, 0, 0)
    cum_acc = np.insert(cum_acc, 0, 0)
    
    # Calculate Gini
    gini = 1.0 - np.sum((cum_pop[1:] - cum_pop[:-1]) * (cum_acc[1:] + cum_acc[:-1]))
    return gini

def train_rf_and_explain(df_features):
    """
    Train Random Forest and extract SHAP values for driver attribution.
    """
    X = df_features[['Total_Population', 'Mean_NTL', 'Total_GS_Area', 'Terrain_Ruggedness']]
    y = df_features['Gini_Coefficient']
    
    # Train model
    rf = RandomForestRegressor(n_estimators=500, random_state=42)
    rf.fit(X, y)
    print(f"Model R-squared: {rf.score(X, y):.3f}")
    
    # SHAP explainer
    explainer = shap.TreeExplainer(rf)
    shap_values = explainer.shap_values(X)
    
    # Generate SHAP summary plot
    shap.summary_plot(shap_values, X, show=False)
    plt.savefig("./figures/Fig5_SHAP_Summary.png", dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    print("Calculating Gini and attributing drivers via ML...")
    # Load processed dataframe containing all 118 cities' metrics
    # df = pd.read_csv("./data/processed/Global_118_Cities_Equity_Metrics.csv")
    # train_rf_and_explain(df)