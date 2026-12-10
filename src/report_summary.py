"""Summarise a dataframe for a first-pass review of a report export.

Returns a plain dict (easy to log or serialise) and prints a short
human-readable summary.
"""

import pandas as pd


def summarise(df: pd.DataFrame, top_n: int = 5) -> dict:
    """Build a summary of a dataframe.

    Parameters
    ----------
    df : pd.DataFrame
        Dataframe to summarise.
    top_n : int, default 5
        How many top values to list per categorical column.

    Returns
    -------
    dict
        Dictionary with:
        - ``row_count``: number of rows
        - ``column_count``: number of columns
        - ``columns``: list of column names
        - ``nulls_per_column``: {column: number of missing values}
        - ``numeric_summary``: {column: describe() as dict} for numeric columns
        - ``top_values``: {column: {value: count}} for categorical columns
    """
    numeric = df.select_dtypes(include="number")
    categorical = df.select_dtypes(include=["object", "category", "string"])

    summary = {
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        "columns": list(df.columns),
        "nulls_per_column": {col: int(df[col].isna().sum()) for col in df.columns},
        "numeric_summary": {
            col: {k: float(v) for k, v in numeric[col].describe().items()}
            for col in numeric.columns
        },
        "top_values": {
            col: {str(k): int(v) for k, v in df[col].value_counts(dropna=True).head(top_n).items()}
            for col in categorical.columns
        },
    }
    return summary


def print_summary(summary: dict) -> None:
    """Print a short text summary produced by :func:`summarise`.

    Parameters
    ----------
    summary : dict
        The dict returned by :func:`summarise`.
    """
    print(f"Rows: {summary['row_count']} | Columns: {summary['column_count']}")
    print(f"Columns: {', '.join(summary['columns'])}")
    print("Nulls per column:")
    for col, n in summary["nulls_per_column"].items():
        print(f"  - {col}: {n}")
    if summary["numeric_summary"]:
        print("Numeric columns:")
        for col, stats in summary["numeric_summary"].items():
            print(
                f"  - {col}: mean={stats['mean']:.2f}, "
                f"min={stats['min']:.2f}, max={stats['max']:.2f}"
            )
    if summary["top_values"]:
        print("Top values per categorical column:")
        for col, values in summary["top_values"].items():
            print(f"  - {col}: {values}")
