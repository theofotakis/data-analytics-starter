"""Chart helpers built on matplotlib.

Charts are saved to files, never shown interactively, so the scripts
work the same way in a notebook, a terminal or an automated run.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # Non-interactive backend: save to file only.
import matplotlib.pyplot as plt
import pandas as pd


def _ensure_parent(path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def bar_chart(
    df: pd.DataFrame,
    category_col: str,
    value_col: str,
    output_path: str | Path,
    title: str | None = None,
) -> Path:
    """Save a bar chart of ``value_col`` summed per ``category_col``.

    Parameters
    ----------
    df : pd.DataFrame
        Source data.
    category_col : str
        Column with the categories (x axis).
    value_col : str
        Numeric column to sum (y axis).
    output_path : str or Path
        Where to save the PNG file.
    title : str, optional
        Chart title; defaults to ``"<value> by <category>"``.

    Returns
    -------
    Path
        The path the chart was saved to.
    """
    grouped = df.groupby(category_col)[value_col].sum().sort_values(ascending=False)
    output_path = _ensure_parent(output_path)

    fig, ax = plt.subplots()
    grouped.plot(kind="bar", ax=ax)
    ax.set_title(title or f"{value_col} by {category_col}")
    ax.set_xlabel(category_col)
    ax.set_ylabel(value_col)
    fig.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)
    return output_path


def monthly_trend(
    df: pd.DataFrame,
    month_col: str,
    value_col: str,
    output_path: str | Path,
    title: str | None = None,
) -> Path:
    """Save a line chart of ``value_col`` summed per month.

    The month column may hold strings (e.g. ``"2026-01"``) or datetimes;
    values are sorted chronologically when possible, otherwise by label.

    Parameters
    ----------
    df : pd.DataFrame
        Source data.
    month_col : str
        Column with the month (x axis).
    value_col : str
        Numeric column to sum (y axis).
    output_path : str or Path
        Where to save the PNG file.
    title : str, optional
        Chart title; defaults to ``"<value> by month"``.

    Returns
    -------
    Path
        The path the chart was saved to.
    """
    grouped = df.groupby(month_col)[value_col].sum()
    try:
        grouped.index = pd.to_datetime(grouped.index)
    except (ValueError, TypeError):
        pass
    grouped = grouped.sort_index()
    output_path = _ensure_parent(output_path)

    fig, ax = plt.subplots()
    grouped.plot(kind="line", marker="o", ax=ax)
    ax.set_title(title or f"{value_col} by month")
    ax.set_xlabel(month_col)
    ax.set_ylabel(value_col)
    fig.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)
    return output_path
