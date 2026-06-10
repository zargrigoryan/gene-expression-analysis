import pandas as pd
import numpy as np


class GeneAnalyzer:
    """Performs analysis on gene expression data."""

    def __init__(self, df):
        """Stores the dataset containing gene values and cancer types."""

        self.df = df

    def compute_variance(self):
        """Computes the variance of each gene across all samples."""

        # Removes label column
        gene_data = self.df.drop(columns=["Class"])

        # Computes variance for each gene
        variances = gene_data.var()

        return variances
    
    def find_top_variable_genes(self, n=20):
        """Finds the top N genes with the highest variance.
        (Genes with higher variance show greater differences
        in expression across the dataset and are considered 
        more informative)."""

        variances = self.compute_variance()

        # Sorts genes by variance to get top N genes
        top_variable_genes = variances.sort_values(ascending=False).head(n)

        return top_variable_genes

    def compute_group_means(self):
        """Computes average gene expression for each cancer type."""

        group_means = self.df.groupby("Class").mean()

        return group_means

    def compare_gene_expression(self, cancer1, cancer2, top_n=20): 
        """Compares two cancer types and returns genes with the largest differences."""

        group_means = self.compute_group_means()

        # Difference in expression
        diff = group_means.loc[cancer1] - group_means.loc[cancer2]

        # Ranks genes by magnitude of difference
        top_diff = diff.abs().sort_values(ascending=False).head(top_n)

        # Returns signed values sorted for visualization
        return diff.loc[top_diff.index].sort_values()

    def find_discriminative_genes(self, top_n=20):
        """Returns genes that vary the most among all cancer types."""

        group_means = self.compute_group_means()
        variation = group_means.var()

        # Variance across cancer types
        return variation.sort_values(ascending=False).head(top_n)

    def compute_gene_statistics(self, genes):
        """Computes mean and standard deviation for selected genes."""

        gene_data = self.df[genes]

        # Calculates means and standard deviations
        means = np.mean(gene_data, axis=0)
        stds = np.std(gene_data, axis=0)

        # Stores results in a DataFrame
        stats = pd.DataFrame({"Mean": means, "Std": stds}, index=gene_data.columns)

        return stats
