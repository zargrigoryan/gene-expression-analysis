import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Changes font of all texts to Times New Roman
plt.rcParams["font.family"] = "Times New Roman" 


class Visualizer:
    """Handles the visualization of gene expression analysis results."""

    def __init__(self):
        """Initializes the Visualizer class."""
        pass

    def plot_top_genes(self, top_genes):
        """Plots the top genes with the highest variance."""

        # Creates larger figure for better readability
        plt.figure(figsize=(10, 6))

        # Initializes the type of plot
        top_genes.plot(kind="bar")

        # Adds a title and changes font size and boldness
        plt.title("Top 20 Most Variable Genes", fontsize=15, fontweight="bold")

        # Adds labels on X and Y axes and changes font size and boldness
        plt.xlabel("Genes", fontsize=12, fontweight="bold")
        plt.ylabel("Variance", fontsize=12, fontweight="bold")

        # Rotates gene labels to prevent overlapping
        plt.xticks(rotation=45, ha="right")

        # Adjusts spacing so labels and title fit properly
        plt.tight_layout()
        
        # Sets y-axis limit to 100
        plt.ylim(0, 100)

        # Displays the final plot
        plt.show()

    def plot_compare_gene_expression(self, diff, cancer1="Cancer1", cancer2="Cancer2"):
        """Plots genes with the largest expression differences between 2 cancer types."""

        plt.figure(figsize=(10, 6))

        # Colors negative values red and positive values blue
        colors = ["red" if value < 0 else "blue" for value in diff]

        diff.plot(kind="bar", color=colors)
        plt.title(f"Top 20 Gene Expression Differences: {cancer1} vs. {cancer2}", fontsize=15, fontweight="bold")
        plt.xlabel("Genes", fontsize=12, fontweight="bold")
        plt.ylabel(f"Expression Difference ({cancer1} - {cancer2})", fontsize=12, fontweight="bold")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.show()

    def plot_group_heatmap(self, data):
        """Plots a heatmap of the average gene expression using selected genes."""
        plt.figure(figsize=(10, 6))

        # Displays gene expression data as a color-based heatmap
        plt.imshow(data, aspect="auto", cmap="coolwarm")   

        # Adds a color scale to show intensity of expressions
        cbar = plt.colorbar(label="Average Expression")  

        # Changes fontsize and boldness of colorbar label
        cbar.set_label("Average Expression", fontsize=11, fontweight="bold")

        plt.title("Average Gene Expression Across Cancer Types (Top 20 Discriminative)", fontsize=15, fontweight="bold")
        plt.xlabel("Genes", fontsize=12, fontweight="bold")
        plt.ylabel("Cancer Type", fontsize=12, fontweight="bold")

        # Adds gene names to the x-axis and rotates them for better readability
        plt.xticks(range(len(data.columns)), data.columns, rotation=45)

        # Adds cancer type labels to the y-axis
        plt.yticks(range(len(data.index)), data.index)

        plt.tight_layout()
        plt.show()

    def plot_cancer_wordcloud(self, cancer_counts):
        """Creates a word cloud based on frequencies of cancer types."""

        # Converts counts to dictionary
        frequencies = cancer_counts.to_dict()

        # Generates word cloud with specified dimensions and background color
        wordcloud = WordCloud(
            width=800,
            height=400,
            background_color="white"
        ).generate_from_frequencies(frequencies)

        plt.figure(figsize=(10, 5))

        # Displays generated word cloud with smoother image rendering
        plt.imshow(wordcloud, interpolation="bilinear")

        # Hides axis lines and tick marks
        plt.axis("off")

        plt.title("Cancer Type Frequencies", fontsize=15, fontweight="bold")
        plt.tight_layout()
        plt.show()

    def plot_forest_statistics(self, stats):
        """Plots mean gene expression with standard deviation."""

        plt.figure(figsize=(10, 8))

        # Sorts genes by mean expression values
        stats = stats.sort_values(by="Mean")

        # Creates y-axis positions for each gene
        y_positions = range(len(stats))

        # Creates forest plot with horizontal error bars
        plt.errorbar(
            stats["Mean"],
            y_positions, # Positions genes along y-axis
            xerr=stats["Std"], # Adds standard deviation as horizontal error bars
            fmt="o", # Displays each mean value as a point
            capsize=5 # Adds small caps at the ends of the error bars
        )

        plt.yticks(y_positions, stats.index)
        plt.xlabel("Mean Expression ± Standard Deviation", fontsize=12, fontweight="bold")
        plt.ylabel("Genes", fontsize=12, fontweight="bold")
        plt.title("Forest Plot of Gene Statistics", fontsize=14, fontweight="bold")
        plt.tight_layout()
        plt.show()