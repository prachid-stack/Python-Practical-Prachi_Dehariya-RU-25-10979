# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 4 | Question: 4.3
import numpy as np


def run_matrix_analytics():
    rng = np.random.default_rng(42)
    matrix = rng.integers(50, 200, size=120).astype(float).reshape(30, 4)
    window_view = matrix.reshape(3, 10, 4)

    # Inject sample missing/invalid entries to test cleaning
    matrix[3, 1] = np.nan
    matrix[19, 2] = -1.0

    valid_only = np.where(matrix < 0, np.nan, matrix)
    col_medians = np.nanmedian(valid_only, axis=0)
    cleaned = np.where(np.isnan(matrix) | (matrix < 0), col_medians, matrix)

    p90 = np.percentile(cleaned, 90)
    row_sums = cleaned.sum(axis=1, keepdims=True)
    normalized = cleaned / row_sums

    print("Cleaned shape:", cleaned.shape, "| Window shape:", window_view.shape)
    print("Column sums:", np.round(cleaned.sum(axis=0), 2))
    print("Column std:", np.round(cleaned.std(axis=0), 2))
    print("Column argmax:", cleaned.argmax(axis=0))
    print("Values > 90th percentile count:", int((cleaned > p90).sum()))
    print("Row 0 normalized:", np.round(normalized[0], 3))


if __name__ == "__main__":
    run_matrix_analytics()
    