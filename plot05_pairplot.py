#!/usr/bin/env python3
"""
Plot 05: Pairplot Visualization - Key Wine Features
ICL01 - Information Visualization Project
Wine Quality Dataset Analysis
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for server
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def create_pairplot():
    """Create pairplot showing relationships between key wine features"""
    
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
        
        # Select key features for pairplot as specified (including wine_type for hue)
        key_features = ['citric acid', 'residual sugar', 'pH', 'sulphates', 'alcohol', 'quality', 'wine_type']
        subset_data = data[key_features]
        
        # Set up the plot style
        plt.style.use('default')
        
        # Create a single pairplot with wine_type as hue for clear distinction
        g = sns.pairplot(subset_data, 
                         hue='wine_type',
                         palette={'white': 'lightblue', 'red': 'lightcoral'},
                         plot_kws={'alpha': 0.7, 's': 20, 'edgecolors': 'black', 'linewidth': 0.5},
                         diag_kind='hist',
                         height=2.5,
                         corner=False)
        
        # Customize the plot
        g.fig.suptitle('Pairwise Relationships: White Wine vs Red Wine Key Features', 
                       fontsize=16, fontweight='bold', y=1.02)
        
        # Update legend to be more descriptive
        g._legend.set_title('Wine Type')
        g._legend.get_texts()[0].set_text('White Wine')
        g._legend.get_texts()[1].set_text('Red Wine')
        
        # Adjust layout and save
        plt.tight_layout()
        plt.savefig('plot05_pairplot.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Print insights about the selected features
        print("\nWhite Wine Pairplot Analysis:")
        print("-" * 50)
        print("Selected features for pairplot:")
        for feature in key_features[:-2]:  # Exclude quality and wine_type from this list
            print(f"  - {feature}")
        
        print(f"\nWhite wine quality distribution:")
        white_quality_counts = subset_data[subset_data['wine_type'] == 'white']['quality'].value_counts().sort_index()
        for quality, count in white_quality_counts.items():
            print(f"  Quality {quality}: {count} samples")
        
        print("\nRed Wine Pairplot Analysis:")
        print("-" * 50)
        print("Selected features for pairplot:")
        for feature in key_features[:-2]:  # Exclude quality and wine_type from this list
            print(f"  - {feature}")
        
        print(f"\nRed wine quality distribution:")
        red_quality_counts = subset_data[subset_data['wine_type'] == 'red']['quality'].value_counts().sort_index()
        for quality, count in red_quality_counts.items():
            print(f"  Quality {quality}: {count} samples")
        
        # Print feature statistics
        print(f"\nWhite Wine feature ranges:")
        white_features = subset_data[subset_data['wine_type'] == 'white']
        for feature in key_features[:-2]:  # Exclude quality and wine_type
            print(f"  {feature}: {white_features[feature].min():.2f} - {white_features[feature].max():.2f}")
        
        print(f"\nRed Wine feature ranges:")
        red_features = subset_data[subset_data['wine_type'] == 'red']
        for feature in key_features[:-2]:  # Exclude quality and wine_type
            print(f"  {feature}: {red_features[feature].min():.2f} - {red_features[feature].max():.2f}")
        
        print("\nPairplot saved as plot05_pairplot.png")
        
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
            
            # Add wine_type column to distinguish white and red wines
            white_data['wine_type'] = 'white'
            red_data['wine_type'] = 'red'
            
            # Combine datasets for single pairplot
            combined_data = pd.concat([white_data, red_data], ignore_index=True)
            
            # Select key features for pairplot as specified (including wine_type for hue)
            key_features = ['citric acid', 'residual sugar', 'pH', 'sulphates', 'alcohol', 'quality', 'wine_type']
            subset_data = combined_data[key_features]
            
            # Set up the plot style
            plt.style.use('default')
            
            # Create a single pairplot with wine_type as hue for clear distinction
            g = sns.pairplot(subset_data, 
                             hue='wine_type',
                             palette={'white': 'lightblue', 'red': 'lightcoral'},
                             plot_kws={'alpha': 0.7, 's': 20, 'edgecolors': 'black', 'linewidth': 0.5},
                             diag_kind='hist',
                             height=2.5,
                             corner=False)
            
            # Customize the plot
            g.fig.suptitle('Pairwise Relationships: White Wine vs Red Wine Key Features', 
                           fontsize=16, fontweight='bold', y=1.02)
            
            # Update legend to be more descriptive
            g._legend.set_title('Wine Type')
            g._legend.get_texts()[0].set_text('White Wine')
            g._legend.get_texts()[1].set_text('Red Wine')
            
            # Adjust layout and save
            plt.tight_layout()
            plt.savefig('plot05_pairplot.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            # Print insights about the selected features
            print("\nWhite Wine Pairplot Analysis:")
            print("-" * 50)
            print("Selected features for pairplot:")
            for feature in key_features[:-2]:  # Exclude quality and wine_type from this list
                print(f"  - {feature}")
            
            print(f"\nWhite wine quality distribution:")
            white_quality_counts = subset_data[subset_data['wine_type'] == 'white']['quality'].value_counts().sort_index()
            for quality, count in white_quality_counts.items():
                print(f"  Quality {quality}: {count} samples")
            
            print("\nRed Wine Pairplot Analysis:")
            print("-" * 50)
            print("Selected features for pairplot:")
            for feature in key_features[:-2]:  # Exclude quality and wine_type from this list
                print(f"  - {feature}")
            
            print(f"\nRed wine quality distribution:")
            red_quality_counts = subset_data[subset_data['wine_type'] == 'red']['quality'].value_counts().sort_index()
            for quality, count in red_quality_counts.items():
                print(f"  Quality {quality}: {count} samples")
            
            # Print feature statistics
            print(f"\nWhite Wine feature ranges:")
            white_features = subset_data[subset_data['wine_type'] == 'white']
            for feature in key_features[:-2]:  # Exclude quality and wine_type
                print(f"  {feature}: {white_features[feature].min():.2f} - {white_features[feature].max():.2f}")
            
            print(f"\nRed Wine feature ranges:")
            red_features = subset_data[subset_data['wine_type'] == 'red']
            for feature in key_features[:-2]:  # Exclude quality and wine_type
                print(f"  {feature}: {red_features[feature].min():.2f} - {red_features[feature].max():.2f}")
            
            print("\nPairplot saved as plot05_pairplot.png")
            
        except FileNotFoundError:
            # Final fallback to combined dataset
            X = pd.read_csv('wine_features.csv')
            y = pd.read_csv('wine_targets.csv')
            print("Loaded combined wine dataset")
            
            # Combine features and target for easier plotting
            data = pd.concat([X, y], axis=1)
            
            # Select key features for pairplot as specified
            key_features = ['citric acid', 'residual sugar', 'pH', 'sulphates', 'alcohol', 'quality']
            subset_data = data[key_features]
            
            # Set up the plot style
            plt.style.use('default')
            
            # Create pairplot
            g = sns.pairplot(subset_data, 
                             hue='quality',
                             palette='viridis',
                             plot_kws={'alpha': 0.6, 's': 20},
                             diag_kind='hist',
                             height=2.5,
                             corner=False)
            
            # Customize the plot
            g.fig.suptitle('Pairwise Relationships of Key Wine Quality Features', 
                           fontsize=16, fontweight='bold', y=1.02)
            
            # Adjust layout and save
            plt.tight_layout()
            plt.savefig('plot05_pairplot.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            # Print insights about the selected features
            print("\nPairplot Analysis:")
            print("-" * 50)
            print("Selected features for pairplot:")
            for feature in key_features[:-1]:  # Exclude quality from this list
                print(f"  - {feature}")
            
            print(f"\nQuality distribution:")
            quality_counts = subset_data['quality'].value_counts().sort_index()
            for quality, count in quality_counts.items():
                print(f"  Quality {quality}: {count} samples")
            
            # Print feature statistics
            print(f"\nFeature ranges:")
            for feature in key_features[:-1]:
                print(f"  {feature}: {subset_data[feature].min():.2f} - {subset_data[feature].max():.2f}")
            
            print("\nPairplot saved as plot05_pairplot.png")

if __name__ == "__main__":
    create_pairplot()