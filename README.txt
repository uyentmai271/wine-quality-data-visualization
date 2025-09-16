Dataset Information for ICL01 - Information Visualization Project

Dataset Name: Wine Quality
Dataset URL: https://archive.ics.uci.edu/dataset/186/wine+quality

Description:
This dataset contains physicochemical properties of red and white vinho verde wine samples from northern Portugal. The dataset includes 6,497 wine samples with 11 physicochemical features (fixed acidity, volatile acidity, citric acid, residual sugar, chlorides, free sulfur dioxide, total sulfur dioxide, density, pH, sulphates, alcohol) and one target variable (quality score from 0-10). The goal is to model wine quality based on these physicochemical tests, making it suitable for both classification and regression tasks. The dataset is well-suited for visualization analysis as it contains multiple continuous variables that can reveal interesting relationships and patterns in wine characteristics.

Key Statistics:
- Total samples: 6,497 wines
- White wines: 4,898 samples (75.4%)
- Red wines: 1,599 samples (24.6%)
- Features: 11 physicochemical properties
- Target: Quality score (3-9 for white wines, 3-8 for red wines)
- No missing values
- All features are continuous numerical variables

Data Sources:
- winequality-red.csv: 1,599 red wine samples
- winequality-white.csv: 4,898 white wine samples
- Combined dataset: wine_data.csv (created by data_import_separate_server.py)

Visualization Analysis:
This project creates five comprehensive visualizations comparing white wine vs red wine characteristics:

1. Histogram (plot01_histogram.py): Density distribution comparison
   - Shows red wines are denser (0.9967 g/cm³) than white wines (0.9940 g/cm³)
   - Reveals distinct density patterns between wine types

2. Scatter Plot (plot02_scatter.py): Alcohol vs Citric Acid relationship
   - White wine: Negative correlation (-0.076) between alcohol and citric acid
   - Red wine: Positive correlation (+0.110) between alcohol and citric acid
   - Shows opposite relationships for different wine types

3. Boxplot (plot03_boxplot.py): Residual Sugar distribution by quality
   - White wines: Much higher sugar range (0.60-65.80 g/dm³)
   - Red wines: Lower sugar range (0.90-15.50 g/dm³)
   - No clear relationship between sugar content and quality

4. Heatmap (plot04_heatmap.py): Correlation matrices for both wine types
   - Alcohol content is the strongest quality predictor for both wine types
   - Red wine: Alcohol (+0.476), Volatile acidity (-0.391), Sulphates (+0.251)
   - White wine: Alcohol (+0.436), Density (-0.307), Chlorides (-0.210)

5. Pairplot (plot05_pairplot.py): Pairwise relationships of key features
   - Shows distinct feature profiles between wine types
   - Reveals complex relationships between citric acid, residual sugar, pH, sulphates, and alcohol


