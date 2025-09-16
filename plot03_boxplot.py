#!/usr/bin/env python3
"""
Plot 03: Boxplot Visualization - Residual Sugar by Wine Quality
ICL01 - Information Visualization Project
Wine Quality Dataset Analysis
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for server
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def create_boxplot():
    """Create boxplot comparing residual sugar distribution by wine quality for white vs red wine"""
    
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
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
        
        # Get quality scores for both wine types
        white_quality_scores = sorted(white_data['quality'].unique())
        red_quality_scores = sorted(red_data['quality'].unique())
        
        # Create boxplot for white wine
        white_box_data = [white_data[white_data['quality'] == q]['residual sugar'].values for q in white_quality_scores]
        white_box_plot = ax1.boxplot(white_box_data,
                                    labels=white_quality_scores,
                                    patch_artist=True,
                                    notch=True,
                                    showfliers=True)
        
        # Color the white wine boxes
        white_colors = plt.cm.Blues(np.linspace(0.3, 0.8, len(white_box_plot['boxes'])))
        for patch, color in zip(white_box_plot['boxes'], white_colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        ax1.set_title('White Wine: Residual Sugar by Quality', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Wine Quality Score', fontsize=12)
        ax1.set_ylabel('Residual Sugar (g/dm³)', fontsize=12)
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Add mean markers for white wine
        white_means = [white_data[white_data['quality'] == q]['residual sugar'].mean() for q in white_quality_scores]
        ax1.plot(range(1, len(white_quality_scores) + 1), white_means, 'bo', markersize=8, label='Mean')
        ax1.legend()
        
        # Create boxplot for red wine
        red_box_data = [red_data[red_data['quality'] == q]['residual sugar'].values for q in red_quality_scores]
        red_box_plot = ax2.boxplot(red_box_data,
                                  labels=red_quality_scores,
                                  patch_artist=True,
                                  notch=True,
                                  showfliers=True)
        
        # Color the red wine boxes
        red_colors = plt.cm.Reds(np.linspace(0.3, 0.8, len(red_box_plot['boxes'])))
        for patch, color in zip(red_box_plot['boxes'], red_colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        ax2.set_title('Red Wine: Residual Sugar by Quality', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Wine Quality Score', fontsize=12)
        ax2.set_ylabel('Residual Sugar (g/dm³)', fontsize=12)
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Add mean markers for red wine
        red_means = [red_data[red_data['quality'] == q]['residual sugar'].mean() for q in red_quality_scores]
        ax2.plot(range(1, len(red_quality_scores) + 1), red_means, 'ro', markersize=8, label='Mean')
        ax2.legend()
        
        # Overall title
        fig.suptitle('Residual Sugar Distribution by Wine Quality: White vs Red Wine', 
                    fontsize=16, fontweight='bold', y=0.98)
        
        # Adjust layout and save
        plt.tight_layout()
        plt.savefig('plot03_boxplot.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Print comparison statistics
        print("\nWhite Wine Residual Sugar Statistics by Quality:")
        print("-" * 60)
        for quality in white_quality_scores:
            subset = white_data[white_data['quality'] == quality]['residual sugar']
            print(f"Quality {quality}: Mean={subset.mean():.2f} g/dm³, "
                  f"Median={subset.median():.2f} g/dm³, "
                  f"Std={subset.std():.2f} g/dm³, "
                  f"Count={len(subset)}")
        
        print("\nRed Wine Residual Sugar Statistics by Quality:")
        print("-" * 60)
        for quality in red_quality_scores:
            subset = red_data[red_data['quality'] == quality]['residual sugar']
            print(f"Quality {quality}: Mean={subset.mean():.2f} g/dm³, "
                  f"Median={subset.median():.2f} g/dm³, "
                  f"Std={subset.std():.2f} g/dm³, "
                  f"Count={len(subset)}")
        
        # Overall comparison
        print(f"\nOverall White Wine residual sugar range: {white_data['residual sugar'].min():.2f} - {white_data['residual sugar'].max():.2f} g/dm³")
        print(f"Overall Red Wine residual sugar range: {red_data['residual sugar'].min():.2f} - {red_data['residual sugar'].max():.2f} g/dm³")
        print("Boxplot saved as plot03_boxplot.png")
        
    except (FileNotFoundError, ValueError) as e:
        print(f"Error loading wine_data.csv: {e}")
        print("Please run data_import_separate.py first to create the combined dataset")
        
        # Fallback to combined dataset
        X = pd.read_csv('wine_features.csv')
        y = pd.read_csv('wine_targets.csv')
        print("Loaded combined wine dataset")
        
        # Combine features and target for easier plotting
        data = pd.concat([X, y], axis=1)
        
        # Set up the plot style
        plt.style.use('default')
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # Create boxplot
        quality_scores = sorted(data['quality'].unique())
        box_data = [data[data['quality'] == q]['residual sugar'].values for q in quality_scores]
        
        box_plot = ax.boxplot(box_data,
                             labels=quality_scores,
                             patch_artist=True,
                             notch=True,
                             showfliers=True)
        
        # Color the boxes with a gradient
        colors = plt.cm.Set3(np.linspace(0, 1, len(box_plot['boxes'])))
        for patch, color in zip(box_plot['boxes'], colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        # Customize the plot
        ax.set_title('Residual Sugar Distribution by Wine Quality Score', 
                    fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Wine Quality Score', fontsize=12)
        ax.set_ylabel('Residual Sugar (g/dm³)', fontsize=12)
        
        # Add grid for better readability
        ax.grid(True, alpha=0.3, axis='y')
        
        # Add mean markers
        means = [data[data['quality'] == q]['residual sugar'].mean() for q in quality_scores]
        ax.plot(range(1, len(quality_scores) + 1), means, 'ro', markersize=8, label='Mean')
        ax.legend()
        
        # Adjust layout and save
        plt.tight_layout()
        plt.savefig('plot03_boxplot.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Print summary statistics by quality
        print("\nResidual Sugar Statistics by Wine Quality:")
        print("-" * 60)
        for quality in quality_scores:
            subset = data[data['quality'] == quality]['residual sugar']
            print(f"Quality {quality}: Mean={subset.mean():.2f} g/dm³, "
                  f"Median={subset.median():.2f} g/dm³, "
                  f"Std={subset.std():.2f} g/dm³, "
                  f"Count={len(subset)}")
        
        # Print overall insights
        print(f"\nOverall residual sugar range: {data['residual sugar'].min():.2f} - {data['residual sugar'].max():.2f} g/dm³")
        print("Boxplot saved as plot03_boxplot.png")

if __name__ == "__main__":
    create_boxplot()