import pandas as pd


# Data validation
def validate_counts(data):

    # Empty matrix
    if data.empty:
        raise ValueError("The gene expression matrix is empty.")

    # Missing values
    if data.isna().any().any():
        raise ValueError("Missing values detected.")

    # Duplicated genes
    if data.index.duplicated().any():
        raise ValueError("Duplicated genes detected.")

    # Duplicated samples
    if data.columns.duplicated().any():
        raise ValueError("Duplicated samples detected.")

    # Invalid gene identifiers
    if data.index.isna().any():
        raise ValueError("Missing gene identifiers.")

    if (data.index.astype(str).str.strip() == "").any():
        raise ValueError("Empty gene identifiers.")

    # Non-numeric columns
    if not all(data.dtypes.apply(pd.api.types.is_numeric_dtype)):
        raise ValueError("Non-numeric columns detected.")

    # Negative values
    if (data < 0).any().any():
        raise ValueError("Negative values detected.")

    print("Data validation completed.")

    return data


# Load gene expression matrix
def load_counts(file_path):

    compression = "gzip" if str(file_path).endswith(".gz") else None

    data = pd.read_csv(
        file_path,
        sep="\t",
        index_col=0,
        compression=compression
    )

    data = validate_counts(data)

    return data


# Initial data exploration
def explore_counts(data):

    print("First 5 rows of the gene expression matrix:")
    print(data.head())

    print("\nMatrix dimensions:")
    print(data.shape)

    print("\nSample identifiers:")
    print(data.columns)

    print("\nGene identifiers:")
    print(data.index)

    print("\nDescriptive statistics of gene expression values:")
    print(data.describe())
  

