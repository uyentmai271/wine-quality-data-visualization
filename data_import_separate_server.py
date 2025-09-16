#!/usr/bin/env python3
"""
Data Import Script for Separate Wine Quality CSV Files - SUN SERVER VERSION
ICL01 - Information Visualization Project
Sun Server Compatible Version
"""

import pandas as pd
import numpy as np
import os
import sys

def import_separate_wine_data():
    """Import and combine separate red and white wine CSV files for Sun Server"""
    
    print("Importing separate wine quality datasets for Sun Server...")
    print(f"Current working directory: {os.getcwd()}")
    print(f"Python version: {sys.version}")
    
    # Define comprehensive file paths for Sun Server
    # Try multiple possible locations and naming conventions
    possible_paths = [
        # Current directory variations
        'wine+quality/winequality-red.csv',
        'wine+quality/winequality-white.csv',
        './wine+quality/winequality-red.csv',
        './wine+quality/winequality-white.csv',
        
        # Parent directory variations
        '../wine+quality/winequality-red.csv',
        '../wine+quality/winequality-white.csv',
        
        # Direct file names
        'winequality-red.csv',
        'winequality-white.csv',
        
        # Full path variations (if uploaded to specific locations)
        '/home/umai/public_html/CSC664/ICL01/wine+quality/winequality-red.csv',
        '/home/umai/public_html/CSC664/ICL01/wine+quality/winequality-white.csv',
    ]
    
    # Find red wine file
    red_wine_path = None
    print("\nSearching for red wine file...")
    for path in possible_paths:
        if 'red' in path.lower() and os.path.exists(path):
            red_wine_path = path
            print(f"✓ Found red wine file: {path}")
            break
        elif 'red' in path.lower():
            print(f"✗ Not found: {path}")
    
    if red_wine_path is None:
        print("\n❌ Error: Could not find red wine CSV file!")

        try:
            for item in os.listdir('.'):
                print(f"  {item}")
        except:
            print("  Cannot list directory contents")
        
        # Check if wine_data.csv already exists (from previous run)
        if os.path.exists('wine_data.csv'):
            print("\n🔄 Found existing wine_data.csv file!")
            print("Using existing combined dataset...")
            try:
                existing_data = pd.read_csv('wine_data.csv')
                if 'wine_type' in existing_data.columns:
                    print("✅ Existing dataset contains wine_type column - using it!")
                    features = existing_data.drop(['quality', 'wine_type'], axis=1)
                    targets = existing_data[['quality']]
                    return existing_data, features, targets
                else:
                    print("⚠️  Existing dataset doesn't have wine_type column")
            except Exception as e:
                print(f"❌ Error reading existing wine_data.csv: {e}")
        
        return None, None, None
    
    # Find white wine file
    white_wine_path = None
    print("\nSearching for white wine file...")
    for path in possible_paths:
        if 'white' in path.lower() and os.path.exists(path):
            white_wine_path = path
            print(f"✓ Found white wine file: {path}")
            break
        elif 'white' in path.lower():
            print(f"✗ Not found: {path}")
    
    if white_wine_path is None:
        print("\n❌ Error: Could not find white wine CSV file!")
        return None, None, None
    
    print(f"\n✅ Files found:")
    print(f"- Red wine: {red_wine_path}")
    print(f"- White wine: {white_wine_path}")
    
    try:
        # Load red wine data with error handling
        print("\nLoading red wine data...")
        try:
            red_wine = pd.read_csv(red_wine_path, sep=';')
            print(f"✓ Red wine loaded with semicolon separator")
        except:
            try:
                red_wine = pd.read_csv(red_wine_path, sep=',')
                print(f"✓ Red wine loaded with comma separator")
            except Exception as e:
                print(f"❌ Error loading red wine: {e}")
                return None, None, None
        
        red_wine['wine_type'] = 'red'
        
        # Load white wine data with error handling
        print("Loading white wine data...")
        try:
            white_wine = pd.read_csv(white_wine_path, sep=';')
            print(f"✓ White wine loaded with semicolon separator")
        except:
            try:
                white_wine = pd.read_csv(white_wine_path, sep=',')
                print(f"✓ White wine loaded with comma separator")
            except Exception as e:
                print(f"❌ Error loading white wine: {e}")
                return None, None, None
        
        white_wine['wine_type'] = 'white'
        
        print(f"\nData loaded successfully:")
        print(f"Red wine samples: {len(red_wine)}")
        print(f"White wine samples: {len(white_wine)}")
        
        # Verify column compatibility
        if list(red_wine.columns) != list(white_wine.columns):
            print("⚠️  Warning: Column names don't match between red and white wine files")
            print(f"Red wine columns: {list(red_wine.columns)}")
            print(f"White wine columns: {list(white_wine.columns)}")
        
        # Combine datasets
        print("\nCombining datasets...")
        combined_data = pd.concat([red_wine, white_wine], ignore_index=True)
        
        print(f"Total combined samples: {len(combined_data)}")
        
        # Display basic information
        print("\n=== DATASET OVERVIEW ===")
        print(f"Shape: {combined_data.shape}")
        print(f"Columns: {list(combined_data.columns)}")
        
        # Display wine type distribution
        print(f"\nWine type distribution:")
        print(combined_data['wine_type'].value_counts())
        
        # Display quality distribution by wine type
        print(f"\nWhite wine quality distribution:")
        white_data = combined_data[combined_data['wine_type'] == 'white']
        print(white_data['quality'].value_counts().sort_index())
        
        print(f"\nRed wine quality distribution:")
        red_data = combined_data[combined_data['wine_type'] == 'red']
        print(red_data['quality'].value_counts().sort_index())
        
        # Save combined dataset
        print(f"\n=== SAVING DATA ===")
        try:
            combined_data.to_csv('wine_data.csv', index=False)
            print("✓ wine_data.csv saved successfully")
        except Exception as e:
            print(f"❌ Error saving wine_data.csv: {e}")
            return None, None, None
        
        # Separate features and targets for compatibility with existing scripts
        try:
            features = combined_data.drop(['quality', 'wine_type'], axis=1)
            targets = combined_data[['quality']]
            
            features.to_csv('wine_features.csv', index=False)
            targets.to_csv('wine_targets.csv', index=False)
            
            print("✓ wine_features.csv saved successfully")
            print("✓ wine_targets.csv saved successfully")
        except Exception as e:
            print(f"❌ Error saving feature/target files: {e}")
            return None, None, None
        
        print("\nFiles saved:")
        print("- wine_data.csv (combined dataset with wine_type)")
        print("- wine_features.csv (features only)")
        print("- wine_targets.csv (targets only)")
        
        # Verify saved files
        print("\nVerifying saved files...")
        try:
            test_data = pd.read_csv('wine_data.csv')
            print(f"✓ wine_data.csv verification: {test_data.shape[0]} rows, {test_data.shape[1]} columns")
        except Exception as e:
            print(f"❌ wine_data.csv verification failed: {e}")
        
        return combined_data, features, targets
        
    except Exception as e:
        print(f"❌ Error processing data: {str(e)}")
        print("Please check file format and encoding.")
        import traceback
        traceback.print_exc()
        return None, None, None

if __name__ == "__main__":
    print("=" * 60)
    print("WINE QUALITY DATA IMPORT - SUN SERVER VERSION")
    print("=" * 60)
    
    combined_data, features, targets = import_separate_wine_data()
    
    if combined_data is not None:
        print(f"\n🎉 SUCCESS!")
        print(f"Dataset successfully imported and processed!")
    else:
        print(f"\n❌ ERROR!")
        print(f"Failed to import data.")
    
    print("=" * 60)
