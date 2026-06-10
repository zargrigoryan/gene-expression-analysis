import numpy as np
from src.dataset_handler import DatasetHandler
from src.analyzer import GeneAnalyzer
from src.visualizer import Visualizer

# Loading and merging datasets
handler = DatasetHandler("data/data.csv", "data/labels.csv")
df = handler.load_and_merge()

# Basic dataset inspection
print(df.head())
print("Cancer type counts: ", df["Class"].value_counts())

print("Dataset shape: ", df.shape)
print("Missing values: ", df.isnull().sum().sum())
print("Duplicate rows: ", df.duplicated().sum())

# Calculates overall average gene expression
overall_mean = np.mean(df.drop(columns=["Class"]).values)
print("Overall mean gene expression: ", overall_mean)

# Creates analyzer object
analyzer = GeneAnalyzer(df)

# Analysis 1: Top Variable Genes
top_variable_genes = analyzer.find_top_variable_genes(20)
print("Top Variable Genes: ", top_variable_genes)

# Analysis 2: Average Expression By Cancer Type
group_means = analyzer.compute_group_means()
print("Group means: ", group_means)

# Analysis 3: Genes that differ most between PRAD and LUAD (example)
diff = analyzer.compare_gene_expression("PRAD", "LUAD", 20)
print("Top differences between PRAD and LUAD: ", diff)

# Analysis 4: Genes that differ across all cancer types
discriminative_genes = analyzer.find_discriminative_genes(20)
print("Top discriminative genes across all cancer types: ", discriminative_genes)

# Analysis 5: Gene Statistics
gene_stats = analyzer.compute_gene_statistics(top_variable_genes.index)
print("Gene Statistics: ", gene_stats)

# Creates visualization object
visualizer = Visualizer()

# Plots top variable genes
visualizer.plot_top_genes(top_variable_genes)

# Plots gene expression differences between PRAD and LUAD
visualizer.plot_compare_gene_expression(diff, "PRAD", "LUAD")

# Selects only the top discriminative genes for heatmap
reduced_group_means = group_means[discriminative_genes.index]

# Plots heatmap of gene expression patterns across cancer types
visualizer.plot_group_heatmap(reduced_group_means)

# Counts frequency of each cancer type
cancer_counts = df["Class"].value_counts()

# Plots word cloud of cancer type frequencies
visualizer.plot_cancer_wordcloud(cancer_counts)

# Plots mean expression with standard deviation
visualizer.plot_forest_statistics(gene_stats) 
