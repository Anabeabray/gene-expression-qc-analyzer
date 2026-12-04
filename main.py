import os
import argparse

from src.data_loader import load_counts, explore_counts
from src.filtering import filter_low_expression
from src.normalization import calculate_cpm, log2_transform
from src.filtering_summary import summarize_filtering, save_filtering_summary

from src.visualization import (
    plot_filtering_summary,
    plot_normalization_boxplots,
    plot_library_sizes
)

from src.correlation import (
    calculate_sample_correlation,
    plot_correlation_heatmap
)



def main(input_file):

    data = load_counts(input_file)

    # Initial data exploration
    explore_counts(data)
    print("Initial exploration completed.")

    print("Gene Expression QC Analyzer")

    # Create results directory if it does not exist
    os.makedirs("results", exist_ok=True)

    # 1. Load and validate raw count data
    print("Raw data loaded successfully.")
    print("Original matrix shape:", data.shape)

    # 2. Filter low-expression genes
    filtered_data = filter_low_expression(data)

    print("Filtering completed.")
    print("Filtered matrix shape:", filtered_data.shape)

    # 3. Generate filtering summary
    summary = summarize_filtering(data, filtered_data) 

    # 4. Calculate CPM
    cpm_data = calculate_cpm(filtered_data)

    print("CPM normalization completed.")


    # 5. Apply log2 transformation
    log2_cpm_data = log2_transform(cpm_data)
    print("Log2 transformation completed.")

    # 6. Calculate sample correlation
    correlation_matrix = calculate_sample_correlation(log2_cpm_data)

    print("Sample correlation calculated.")


    # 7. Save processed matrices
    filtered_data.to_csv("results/filtered_counts.csv")
    cpm_data.to_csv("results/cpm_counts.csv")
    log2_cpm_data.to_csv("results/normalized_expression.csv")

    # 8. Save filtering summary
    save_filtering_summary(
    summary,
    "results/filtering_summary.csv"
    )

    # 9. Generate figures

    # Filtering summary
    plot_filtering_summary(
    summary,
    "results/filtering_summary.png"
    )

    # Normalization boxplots
    plot_normalization_boxplots(
        filtered_data,
        cpm_data,
        log2_cpm_data,
        "results/normalization_boxplots.png"
    )

    # Library size distribution
    library_sizes = data.sum(axis=0)            #axis=0 sums over rows, giving total counts per sample

    plot_library_sizes(
        library_sizes,
        "results/library_sizes.png"
    )

    # Sample correlation heatmap
    plot_correlation_heatmap(
        correlation_matrix,
        "results/sample_correlation_heatmap.png"
    )

    print("All processing steps completed successfully.")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description = "Gene Expression QC Analyzer"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the raw gene expression count matrix"
    )

    args = parser.parse_args()

    main(args.input)


