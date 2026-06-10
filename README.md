# Gene Expression Analysis Across Cancer Types

## Overview

This project analyzes gene expression patterns across five cancer types using Python, Pandas, NumPy, and Matplotlib. The goal is to identify differences in gene expression, explore cancer-specific patterns, and visualize the results through multiple statistical and graphical analyses. The original dataset is not included in this repository because it exceeds GitHub's file size limits.

## Dataset

The dataset contains:

- 801 cancer samples
- 20,531 genes
- 5 cancer types:
  - BRCA (Breast Cancer)
  - LUAD (Lung Adenocarcinoma)
  - PRAD (Prostate Adenocarcinoma)
  - COAD (Colon Adenocarcinoma)
  - KIRC (Kidney Renal Clear Cell Carcinoma)

Each row represents a sample, and each column represents a gene expression value.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- WordCloud

## Project Structure

```text
Gene_Expression_Analysis_Project/
│
├── data/
│   ├── data.csv
│   └── labels.csv
│
├── figures/
│   ├── top_variable_genes.png
│   ├── cancer_comparison.png
│   ├── heatmap.png
│   ├── wordcloud.png
│   └── forest_plot.png
│
├── src/
│   ├── dataset_handler.py
│   ├── analyzer.py
│   └── visualizer.py
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Analysis Methods

### Variance Analysis
Identifies genes with the highest variability across samples.

### Group Mean Expression
Calculates average gene expression for each cancer type.

### Cancer Comparison
Compares gene expression differences between PRAD and LUAD.

### Discriminative Gene Analysis
Identifies genes that best distinguish between cancer types.

### Gene Statistics
Computes mean expression and standard deviation for selected genes.

## Visualizations

### Top Variable Genes
Shows the genes with the highest variance across samples.

![Top Variable Genes](figures/top_variable_genes.png)

### PRAD vs LUAD Comparison
Highlights genes with the largest expression differences between the two cancer types.

![Cancer Comparison](figures/cancer_comparison.png)

### Heatmap
Displays average gene expression across cancer types using discriminative genes.

![Heatmap](figures/heatmap.png)

### Word Cloud
Visualizes the frequency of cancer types in the dataset.

![Word Cloud](figures/wordcloud.png)

### Forest Plot
Shows mean gene expression values together with standard deviations.

![Forest Plot](figures/forest_plot.png)

## Key Findings

- Gene expression patterns differ across cancer types.
- Several genes show high variability across samples.
- Distinct expression patterns can be observed for different cancers.
- Visualization techniques help reveal relationships that are difficult to observe directly from raw data.

## Author

- Zara Grigoryan