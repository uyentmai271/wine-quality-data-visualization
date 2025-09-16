#!/usr/bin/env python3
"""
Plot 04: Correlation Heatmap Visualization - All Wine Features
ICL01 - Information Visualization Project
Wine Quality Dataset Analysis
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for server
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def create_heatmap():
    """Create correlation heatmaps for white wine vs red wine features"""
    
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
        
        # Remove wine_type column for correlation analysis
        white_features = white_data.drop('wine_type', axis=1)
        red_features = red_data.drop('wine_type', axis=1)
        
        # Calculate correlation matrices
        white_correlation_matrix = white_features.corr()
        red_correlation_matrix = red_features.corr()
        
        # Set up the plot style
        plt.style.use('default')
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))
        
        # Create heatmap for white wine
        mask1 = np.triu(np.ones_like(white_correlation_matrix, dtype=bool))
        heatmap1 = sns.heatmap(white_correlation_matrix, 
                              mask=mask1,
                              annot=True, 
                              cmap='RdBu_r', 
                              center=0,
                              square=True,
                              fmt='.2f',
                              cbar_kws={"shrink": .8},
                              ax=ax1,
                              annot_kws={'size': 8})
        
        ax1.set_title('White Wine: Feature Correlation Matrix', 
                     fontsize=14, fontweight='bold', pad=20)
        plt.setp(ax1.get_xticklabels(), rotation=45, ha='right', fontsize=10)
        plt.setp(ax1.get_yticklabels(), rotation=0, fontsize=10)
        
        # Create heatmap for red wine
        mask2 = np.triu(np.ones_like(red_correlation_matrix, dtype=bool))
        heatmap2 = sns.heatmap(red_correlation_matrix, 
                              mask=mask2,
                              annot=True, 
                              cmap='RdBu_r', 
                              center=0,
                              square=True,
                              fmt='.2f',
                              cbar_kws={"shrink": .8},
                              ax=ax2,
                              annot_kws={'size': 8})
        
        ax2.set_title('Red Wine: Feature Correlation Matrix', 
                     fontsize=14, fontweight='bold', pad=20)
        plt.setp(ax2.get_xticklabels(), rotation=45, ha='right', fontsize=10)
        plt.setp(ax2.get_yticklabels(), rotation=0, fontsize=10)
        
        # Overall title
        fig.suptitle('Correlation Heatmaps: White Wine vs Red Wine Features', 
                    fontsize=16, fontweight='bold', y=0.98)
        
        # Adjust layout and save
        plt.tight_layout()
        plt.savefig('plot04_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Print correlation insights for white wine
        print("\nWhite Wine Correlation Analysis:")
        print("-" * 60)
        
        # Find strongest correlations with quality for white wine
        white_quality_corr = white_correlation_matrix['quality'].drop('quality').abs().sort_values(ascending=False)
        print("Strongest correlations with wine quality:")
        for feature, corr in white_quality_corr.head(5).items():
            direction = "positive" if white_correlation_matrix.loc[feature, 'quality'] > 0 else "negative"
            print(f"  {feature}: {white_correlation_matrix.loc[feature, 'quality']:.3f} ({direction})")
        
        # Print correlation insights for red wine
        print("\nRed Wine Correlation Analysis:")
        print("-" * 60)
        
        # Find strongest correlations with quality for red wine
        red_quality_corr = red_correlation_matrix['quality'].drop('quality').abs().sort_values(ascending=False)
        print("Strongest correlations with wine quality:")
        for feature, corr in red_quality_corr.head(5).items():
            direction = "positive" if red_correlation_matrix.loc[feature, 'quality'] > 0 else "negative"
            print(f"  {feature}: {red_correlation_matrix.loc[feature, 'quality']:.3f} ({direction})")
        
        # Compare correlations between wine types
        print("\nCorrelation Differences (White vs Red):")
        print("-" * 60)
        for feature in white_quality_corr.index:
            white_corr = white_correlation_matrix.loc[feature, 'quality']
            red_corr = red_correlation_matrix.loc[feature, 'quality']
            diff = abs(white_corr - red_corr)
            print(f"  {feature}: White={white_corr:.3f}, Red={red_corr:.3f}, Diff={diff:.3f}")
        
        print("\nHeatmap saved as plot04_heatmap.png")
        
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
            
            # Calculate correlation matrices
            white_correlation_matrix = white_data.corr()
            red_correlation_matrix = red_data.corr()
            
            # Set up the plot style
            plt.style.use('default')
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))
            
            # Create heatmap for white wine
            mask1 = np.triu(np.ones_like(white_correlation_matrix, dtype=bool))
            heatmap1 = sns.heatmap(white_correlation_matrix, 
                                  mask=mask1,
                                  annot=True, 
                                  cmap='RdBu_r', 
                                  center=0,
                                  square=True,
                                  fmt='.2f',
                                  cbar_kws={"shrink": .8},
                                  ax=ax1,
                                  annot_kws={'size': 8})
            
            ax1.set_title('White Wine: Feature Correlation Matrix', 
                         fontsize=14, fontweight='bold', pad=20)
            plt.setp(ax1.get_xticklabels(), rotation=45, ha='right', fontsize=10)
            plt.setp(ax1.get_yticklabels(), rotation=0, fontsize=10)
            
            # Create heatmap for red wine
            mask2 = np.triu(np.ones_like(red_correlation_matrix, dtype=bool))
            heatmap2 = sns.heatmap(red_correlation_matrix, 
                                  mask=mask2,
                                  annot=True, 
                                  cmap='RdBu_r', 
                                  center=0,
                                  square=True,
                                  fmt='.2f',
                                  cbar_kws={"shrink": .8},
                                  ax=ax2,
                                  annot_kws={'size': 8})
            
            ax2.set_title('Red Wine: Feature Correlation Matrix', 
                         fontsize=14, fontweight='bold', pad=20)
            plt.setp(ax2.get_xticklabels(), rotation=45, ha='right', fontsize=10)
            plt.setp(ax2.get_yticklabels(), rotation=0, fontsize=10)
            
            # Overall title
            fig.suptitle('Correlation Heatmaps: White Wine vs Red Wine Features', 
                        fontsize=16, fontweight='bold', y=0.98)
            
            # Adjust layout and save
            plt.tight_layout()
            plt.savefig('plot04_heatmap.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            # Print correlation insights
            print("\nWhite Wine Correlation Analysis:")
            print("-" * 60)
            white_quality_corr = white_correlation_matrix['quality'].drop('quality').abs().sort_values(ascending=False)
            print("Strongest correlations with wine quality:")
            for feature, corr in white_quality_corr.head(5).items():
                direction = "positive" if white_correlation_matrix.loc[feature, 'quality'] > 0 else "negative"
                print(f"  {feature}: {white_correlation_matrix.loc[feature, 'quality']:.3f} ({direction})")
            
            print("\nRed Wine Correlation Analysis:")
            print("-" * 60)
            red_quality_corr = red_correlation_matrix['quality'].drop('quality').abs().sort_values(ascending=False)
            print("Strongest correlations with wine quality:")
            for feature, corr in red_quality_corr.head(5).items():
                direction = "positive" if red_correlation_matrix.loc[feature, 'quality'] > 0 else "negative"
                print(f"  {feature}: {red_correlation_matrix.loc[feature, 'quality']:.3f} ({direction})")
            
            print("\nHeatmap saved as plot04_heatmap.png")
            
        except FileNotFoundError:
            # Final fallback to combined dataset
            X = pd.read_csv('wine_features.csv')
            y = pd.read_csv('wine_targets.csv')
            print("Loaded combined wine dataset")
            
            # Combine features and target for correlation analysis
            data = pd.concat([X, y], axis=1)
            
            # Calculate correlation matrix
            correlation_matrix = data.corr()
            
            # Set up the plot style
            plt.style.use('default')
            fig, ax = plt.subplots(figsize=(16, 14))
            
            # Create heatmap
            mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
            heatmap = sns.heatmap(correlation_matrix, 
                                 mask=mask,
                                 annot=True, 
                                 cmap='RdBu_r', 
                                 center=0,
                                 square=True,
                                 fmt='.2f',
                                 cbar_kws={"shrink": .8},
                                 ax=ax,
                                 annot_kws={'size': 10})
            
            # Customize the plot
            ax.set_title('Correlation Heatmap of All Wine Quality Features', 
                        fontsize=18, fontweight='bold', pad=20)
            
            # Rotate labels for better readability
            plt.xticks(rotation=45, ha='right', fontsize=11)
            plt.yticks(rotation=0, fontsize=11)
            
            # Adjust layout and save
            plt.tight_layout()
            plt.savefig('plot04_heatmap.png', dpi=300, bbox_inches='tight')
            plt.close()
            
            # Print correlation insights
            print("\nCorrelation Analysis:")
            print("-" * 60)
            
            # Find strongest correlations with quality
            quality_corr = correlation_matrix['quality'].drop('quality').abs().sort_values(ascending=False)
            print("Strongest correlations with wine quality:")
            for feature, corr in quality_corr.head(8).items():
                direction = "positive" if correlation_matrix.loc[feature, 'quality'] > 0 else "negative"
                print(f"  {feature}: {correlation_matrix.loc[feature, 'quality']:.3f} ({direction})")
            
            print("\nHeatmap saved as plot04_heatmap.png")

if __name__ == "__main__":
    create_heatmap()