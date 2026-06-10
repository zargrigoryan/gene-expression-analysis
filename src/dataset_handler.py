import pandas as pd


class DatasetHandler:
    """Handles loading and merging gene expression datasets."""

    def __init__(self, data_path, labels_path):
        """Initializes the DatasetHandler with file paths. 
        data_path: path to the gene expression data,
        labels_path: path to the labels of cancer types."""

        self.data_path = data_path
        self.labels_path = labels_path

    def load_and_merge(self):
        """Loads both datasets and merges them on sample indices,
        returns a single dataset with gene expression data and cancer type labels."""

        # Loads datasets with sample names as indices
        data = pd.read_csv(self.data_path, index_col=0)
        labels = pd.read_csv(self.labels_path, index_col=0)

        # Merges datasets based on sample name indices
        df = data.join(labels)

        return df