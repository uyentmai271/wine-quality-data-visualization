#!/usr/bin/env python3
"""
Plot 01: Histogram Visualization - Wine Density Distribution
ICL01 - Information Visualization Project
Wine Quality Dataset Analysis
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for server
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def create_histogram():
    """Create histogram comparing white wine vs red wine density distributions"""
    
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
        fig, ax = plt.subplots(figsize=(14, 8))
        
        # Create overlapping histograms for comparison
        ax.hist(white_data['density'], bins=30, alpha=0.6, color='lightblue', 
                edgecolor='navy', linewidth=0.5, label='White Wine', density=True)
        ax.hist(red_data['density'], bins=30, alpha=0.6, color='lightcoral', 
                edgecolor='darkred', linewidth=0.5, label='Red Wine', density=True)
        
        # Customize the plot
        ax.set_title('Density Distribution: White Wine vs Red Wine', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Density (g/cm³)', fontsize=12)
        ax.set_ylabel('Density (Normalized Frequency)', fontsize=12)
        
        # Add mean lines for both wine types
        white_mean = white_data['density'].mean()
        red_mean = red_data['density'].mean()
        
        ax.axvline(white_mean, color='navy', linestyle='--', linewidth=2, 
                   label=f'White Wine Mean: {white_mean:.4f}')
        ax.axvline(red_mean, color='darkred', linestyle='--', linewidth=2, 
                   label=f'Red Wine Mean: {red_mean:.4f}')
        
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Adjust layout and save
        plt.tight_layout()
        plt.savefig('plot01_histogram.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Print comparison statistics
        print("\nWhite Wine Density Statistics:")
        print(f"  Mean: {white_mean:.4f} g/cm³")
        print(f"  Std: {white_data['density'].std():.4f} g/cm³")
        print(f"  Range: {white_data['density'].min():.4f} - {white_data['density'].max():.4f} g/cm³")
        print(f"  Count: {len(white_data)} samples")
        
        print("\nRed Wine Density Statistics:")
        print(f"  Mean: {red_mean:.4f} g/cm³")
        print(f"  Std: {red_data['density'].std():.4f} g/cm³")
        print(f"  Range: {red_data['density'].min():.4f} - {red_data['density'].max():.4f} g/cm³")
        print(f"  Count: {len(red_data)} samples")
        
        print(f"\nDifference in means: {abs(white_mean - red_mean):.4f} g/cm³")
        print(f"White wine is {'denser' if white_mean > red_mean else 'less dense'} than red wine")
        print("Histogram saved as plot01_histogram.png")
        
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
            
            # Set up the plot style
            plt.style.use('default')
            fig, ax = plt.subplots(figsize=(14, 8))
            
            # Create overlapping histograms for comparison
            ax.hist(white_X['density'], bins=30, alpha=0.6, color='lightblue', 
                    edgecolor='navy', linewidth=0.5, label='White Wine', density=True)
            ax.hist(red_X['density'], bins=30, alpha=0.6, color='lightcoral', 
                    edgecolor='darkred', linewidth=0.5, label='Red Wine', density=True)
            
            # Customize the plot
            ax.set_title('Density Distribution: White Wine vs Red Wine', fontsize=16, fontweight='bold', pad=20)
            ax.set_xlabel('Density (g/cm³)', fontsize=12)
            ax.set_ylabel('Density (Normalized Frequency)', fontsize=12)
            
            # Add mean lines for both wine types
            white_mean = white_X['density'].mean()
            red_mean = red_X['density'].mean()
            
            ax.axvline(white_mean, color='navy', linestyle='--', linewidth=2, 
                       label=f'White Wine Mean: {white_mean:.4f}')
            ax.axvline(red_mean, color='darkred', linestyle='--', linewidth=2, 
                       label=f'Red Wine Mean: {red_mean:.4f}')
            
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            # Adjust layout and save
            plt.tight_layout()
            plt.savefig('plot01_histogram.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            # Print comparison statistics
            print("\nWhite Wine Density Statistics:")
            print(f"  Mean: {white_mean:.4f} g/cm³")
            print(f"  Std: {white_X['density'].std():.4f} g/cm³")
            print(f"  Range: {white_X['density'].min():.4f} - {white_X['density'].max():.4f} g/cm³")
            print(f"  Count: {len(white_X)} samples")
            
            print("\nRed Wine Density Statistics:")
            print(f"  Mean: {red_mean:.4f} g/cm³")
            print(f"  Std: {red_X['density'].std():.4f} g/cm³")
            print(f"  Range: {red_X['density'].min():.4f} - {red_X['density'].max():.4f} g/cm³")
            print(f"  Count: {len(red_X)} samples")
            
            print(f"\nDifference in means: {abs(white_mean - red_mean):.4f} g/cm³")
            print(f"White wine is {'denser' if white_mean > red_mean else 'less dense'} than red wine")
            print("Histogram saved as plot01_histogram.png")
            
        except FileNotFoundError:
            # Final fallback to combined dataset
            X = pd.read_csv('wine_features.csv')
            y = pd.read_csv('wine_targets.csv')
            print("Loaded combined wine dataset")
            
            # Set up the plot style
            plt.style.use('default')
            fig, ax = plt.subplots(figsize=(12, 8))
            
            # Create histogram for density
            ax.hist(X['density'], bins=40, alpha=0.7, color='darkgreen', edgecolor='black', linewidth=0.5)
            
            # Customize the plot
            ax.set_title('Distribution of Wine Density', fontsize=16, fontweight='bold', pad=20)
            ax.set_xlabel('Density (g/cm³)', fontsize=12)
            ax.set_ylabel('Frequency', fontsize=12)
            
            # Add statistics text
            mean_density = X['density'].mean()
            std_density = X['density'].std()
            median_density = X['density'].median()
            
            ax.axvline(mean_density, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean_density:.4f}')
            ax.axvline(median_density, color='orange', linestyle='--', linewidth=2, label=f'Median: {median_density:.4f}')
            ax.legend()
            
            # Add grid for better readability
            ax.grid(True, alpha=0.3)
            
            # Adjust layout and save
            plt.tight_layout()
            plt.savefig('plot01_histogram.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            # Print summary statistics
            print("\nWine Density Statistics:")
            print(f"Mean: {mean_density:.4f} g/cm³")
            print(f"Standard Deviation: {std_density:.4f} g/cm³")
            print(f"Min: {X['density'].min():.4f} g/cm³")
            print(f"Max: {X['density'].max():.4f} g/cm³")
            print(f"Median: {median_density:.4f} g/cm³")
            print("Histogram saved as plot01_histogram.png")

if __name__ == "__main__":
    create_histogram()
