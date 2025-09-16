#!/usr/bin/env python3
"""
Plot 02: Scatter Plot Visualization - Alcohol vs Citric Acid
ICL01 - Information Visualization Project
Wine Quality Dataset Analysis
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for server
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def create_scatter_plot():
    """Create scatter plot comparing alcohol vs citric acid for white wine vs red wine"""
    
    # Load the data
    try:
        data = pd.read_csv('wine_data.csv')
        print("Loaded wine data with wine_type column")
        
        # Separate white and red wines
        white_data = data[data['wine_type'] == 'white']
        red_data = data[data['wine_type'] == 'red']
        
        print(f"White wines: {len(white_data)} samples")
        print(f"Red wines: {len(red_data)} samples")
        
        # Verify we have the wine_type column
        if 'wine_type' not in data.columns:
            raise ValueError("wine_type column not found in data")
        
        # Set up the plot style
        plt.style.use('default')
        fig, ax = plt.subplots(figsize=(14, 10))
        
        # Create scatter plots for both wine types
        white_scatter = ax.scatter(white_data['alcohol'], white_data['citric acid'], 
                                 c=white_data['quality'], cmap='Blues', 
                                 alpha=0.7, s=60, edgecolors='navy', linewidth=0.5, 
                                 label='White Wine')
        
        red_scatter = ax.scatter(red_data['alcohol'], red_data['citric acid'], 
                               c=red_data['quality'], cmap='Reds', 
                               alpha=0.7, s=60, edgecolors='darkred', linewidth=0.5, 
                               label='Red Wine')
        
        # Customize the plot
        ax.set_title('Alcohol Content vs Citric Acid: White Wine vs Red Wine', 
                    fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Alcohol Content (%)', fontsize=12)
        ax.set_ylabel('Citric Acid (g/dm³)', fontsize=12)
        
        # Add trend lines for both wine types
        # White wine trend line
        white_z = np.polyfit(white_data['alcohol'], white_data['citric acid'], 1)
        white_p = np.poly1d(white_z)
        ax.plot(white_data['alcohol'], white_p(white_data['alcohol']), 
                "b--", alpha=0.8, linewidth=2, label='White Wine Trend')
        
        # Red wine trend line
        red_z = np.polyfit(red_data['alcohol'], red_data['citric acid'], 1)
        red_p = np.poly1d(red_z)
        ax.plot(red_data['alcohol'], red_p(red_data['alcohol']), 
                "r--", alpha=0.8, linewidth=2, label='Red Wine Trend')
        
        # Add grid and legend
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        # Adjust layout and save
        plt.tight_layout()
        plt.savefig('plot02_scatter.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Calculate correlation coefficients
        white_correlation = white_data['alcohol'].corr(white_data['citric acid'])
        red_correlation = red_data['alcohol'].corr(red_data['citric acid'])
        
        print(f"\nWhite Wine - Correlation between alcohol and citric acid: {white_correlation:.3f}")
        print(f"Red Wine - Correlation between alcohol and citric acid: {red_correlation:.3f}")
        
        # Print some insights
        print("\nInsights:")
        print(f"White wine: {'Positive' if white_correlation > 0 else 'Negative'} correlation ({'Strong' if abs(white_correlation) > 0.7 else 'Moderate' if abs(white_correlation) > 0.3 else 'Weak'})")
        print(f"Red wine: {'Positive' if red_correlation > 0 else 'Negative'} correlation ({'Strong' if abs(red_correlation) > 0.7 else 'Moderate' if abs(red_correlation) > 0.3 else 'Weak'})")
        
        # Print range information
        print(f"\nWhite Wine ranges:")
        print(f"  Alcohol: {white_data['alcohol'].min():.1f}% - {white_data['alcohol'].max():.1f}%")
        print(f"  Citric Acid: {white_data['citric acid'].min():.2f} - {white_data['citric acid'].max():.2f} g/dm³")
        
        print(f"\nRed Wine ranges:")
        print(f"  Alcohol: {red_data['alcohol'].min():.1f}% - {red_data['alcohol'].max():.1f}%")
        print(f"  Citric Acid: {red_data['citric acid'].min():.2f} - {red_data['citric acid'].max():.2f} g/dm³")
        
        print("Scatter plot saved as plot02_scatter.png")
        
    except (FileNotFoundError, ValueError) as e:
        print(f"Error loading wine_data.csv: {e}")
        print("Please run data_import_separate.py first to create the combined dataset")
        
        # Fallback to old approach if wine_data.csv doesn't exist
        try:
            white_X = pd.read_csv('white_wine_features.csv')
            red_X = pd.read_csv('red_wine_features.csv')
            white_y = pd.read_csv('white_wine_targets.csv')
            red_y = pd.read_csv('red_wine_targets.csv')
            
            print("Loaded separate white and red wine datasets")
            
            # Combine datasets for easier plotting
            white_data = pd.concat([white_X, white_y], axis=1)
            red_data = pd.concat([red_X, red_y], axis=1)
            
            # Set up the plot style
            plt.style.use('default')
            fig, ax = plt.subplots(figsize=(14, 10))
            
            # Create scatter plots for both wine types
            white_scatter = ax.scatter(white_data['alcohol'], white_data['citric acid'], 
                                     c=white_data['quality'], cmap='Blues', 
                                     alpha=0.7, s=60, edgecolors='navy', linewidth=0.5, 
                                     label='White Wine')
            
            red_scatter = ax.scatter(red_data['alcohol'], red_data['citric acid'], 
                                   c=red_data['quality'], cmap='Reds', 
                                   alpha=0.7, s=60, edgecolors='darkred', linewidth=0.5, 
                                   label='Red Wine')
            
            # Customize the plot
            ax.set_title('Alcohol Content vs Citric Acid: White Wine vs Red Wine', 
                        fontsize=16, fontweight='bold', pad=20)
            ax.set_xlabel('Alcohol Content (%)', fontsize=12)
            ax.set_ylabel('Citric Acid (g/dm³)', fontsize=12)
            
            # Add trend lines for both wine types
            # White wine trend line
            white_z = np.polyfit(white_data['alcohol'], white_data['citric acid'], 1)
            white_p = np.poly1d(white_z)
            ax.plot(white_data['alcohol'], white_p(white_data['alcohol']), 
                    "b--", alpha=0.8, linewidth=2, label='White Wine Trend')
            
            # Red wine trend line
            red_z = np.polyfit(red_data['alcohol'], red_data['citric acid'], 1)
            red_p = np.poly1d(red_z)
            ax.plot(red_data['alcohol'], red_p(red_data['alcohol']), 
                    "r--", alpha=0.8, linewidth=2, label='Red Wine Trend')
            
            # Add grid and legend
            ax.grid(True, alpha=0.3)
            ax.legend()
            
            # Adjust layout and save
            plt.tight_layout()
            plt.savefig('plot02_scatter.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            # Calculate correlation coefficients
            white_correlation = white_data['alcohol'].corr(white_data['citric acid'])
            red_correlation = red_data['alcohol'].corr(red_data['citric acid'])
            
            print(f"\nWhite Wine - Correlation between alcohol and citric acid: {white_correlation:.3f}")
            print(f"Red Wine - Correlation between alcohol and citric acid: {red_correlation:.3f}")
            
            # Print some insights
            print("\nInsights:")
            print(f"White wine: {'Positive' if white_correlation > 0 else 'Negative'} correlation ({'Strong' if abs(white_correlation) > 0.7 else 'Moderate' if abs(white_correlation) > 0.3 else 'Weak'})")
            print(f"Red wine: {'Positive' if red_correlation > 0 else 'Negative'} correlation ({'Strong' if abs(red_correlation) > 0.7 else 'Moderate' if abs(red_correlation) > 0.3 else 'Weak'})")
            
            # Print range information
            print(f"\nWhite Wine ranges:")
            print(f"  Alcohol: {white_data['alcohol'].min():.1f}% - {white_data['alcohol'].max():.1f}%")
            print(f"  Citric Acid: {white_data['citric acid'].min():.2f} - {white_data['citric acid'].max():.2f} g/dm³")
            
            print(f"\nRed Wine ranges:")
            print(f"  Alcohol: {red_data['alcohol'].min():.1f}% - {red_data['alcohol'].max():.1f}%")
            print(f"  Citric Acid: {red_data['citric acid'].min():.2f} - {red_data['citric acid'].max():.2f} g/dm³")
            
            print("Scatter plot saved as plot02_scatter.png")
            
        except FileNotFoundError:
            # Final fallback to combined dataset
            X = pd.read_csv('wine_features.csv')
            y = pd.read_csv('wine_targets.csv')
            print("Loaded combined wine dataset")
            
            # Combine features and target for easier plotting
            data = pd.concat([X, y], axis=1)
            
            # Set up the plot style
            plt.style.use('default')
            fig, ax = plt.subplots(figsize=(12, 8))
            
            # Create scatter plot
            scatter = ax.scatter(data['alcohol'], data['citric acid'], 
                                c=data['quality'], cmap='viridis', 
                                alpha=0.6, s=50, edgecolors='black', linewidth=0.5)
            
            # Customize the plot
            ax.set_title('Relationship Between Alcohol Content and Citric Acid', 
                        fontsize=16, fontweight='bold', pad=20)
            ax.set_xlabel('Alcohol Content (%)', fontsize=12)
            ax.set_ylabel('Citric Acid (g/dm³)', fontsize=12)
            
            # Add colorbar
            cbar = plt.colorbar(scatter, ax=ax)
            cbar.set_label('Wine Quality Score', fontsize=12)
            
            # Add trend line
            z = np.polyfit(data['alcohol'], data['citric acid'], 1)
            p = np.poly1d(z)
            ax.plot(data['alcohol'], p(data['alcohol']), "r--", alpha=0.8, linewidth=2, label='Trend Line')
            
            # Add grid and legend
            ax.grid(True, alpha=0.3)
            ax.legend()
            
            # Adjust layout and save
            plt.tight_layout()
            plt.savefig('plot02_scatter.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            # Calculate correlation coefficient
            correlation = data['alcohol'].corr(data['citric acid'])
            print(f"\nCorrelation between alcohol content and citric acid: {correlation:.3f}")
            
            # Print some insights
            print("\nInsights:")
            print(f"Alcohol and citric acid show a {'positive' if correlation > 0 else 'negative'} correlation")
            print(f"Correlation strength: {'Strong' if abs(correlation) > 0.7 else 'Moderate' if abs(correlation) > 0.3 else 'Weak'}")
            
            # Print range information
            print(f"\nAlcohol range: {data['alcohol'].min():.1f}% - {data['alcohol'].max():.1f}%")
            print(f"Citric acid range: {data['citric acid'].min():.2f} - {data['citric acid'].max():.2f} g/dm³")
            print("Scatter plot saved as plot02_scatter.png")

if __name__ == "__main__":
    create_scatter_plot()