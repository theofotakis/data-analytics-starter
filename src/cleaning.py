"""Data cleaning helpers.

Pure functions: no file I/O on import, no side effects.
Used to prepare report exports (e.g. from SoftOne) for analysis.
"""

import re

import pandas as pd


def normalise_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Normalise column names to lowercase snake_case.

    Strips leading/trailing whitespace, lowercases, replaces any run of
    non-alphanumeric characters with a single underscore, and strips
    leading/trailing underscores. Greek letters are preserved as-is.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    pd.DataFrame
        A copy of ``df`` with normalised column names.
    """
    df = df.copy()
    df.columns = [
        re.sub(r"[^0-9a-zA-Zα-ωΑ-ΩάέήίόύώΆΈΉΊΌΎΏ]+", "_", str(col).strip().lower()).strip("_")
        for col in df.columns
    ]
    return df


def parse_greek_dates(series: pd.Series, dayfirst: bool = True) -> pd.Series:
    """Parse a series of Greek-format dates (dd/mm/yyyy) to datetime.

    Accepts strings such as ``"05/12/2026"`` (and, when dayfirst is False,
    ``"12/05/2026"`` as mm/dd/yyyy). Values that cannot be parsed become
    ``NaT`` instead of raising.

    Parameters
    ----------
    series : pd.Series
        Series of date strings (or mixed values).
    dayfirst : bool, default True
        Whether the first component is the day (Greek convention).

    Returns
    -------
    pd.Series
        Datetime series with unparseable values as ``NaT``.
    """
    return pd.to_datetime(series, dayfirst=dayfirst, errors="coerce")


def strip_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """Strip leading/trailing whitespace from all string cells.

    Non-string values are left untouched.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    pd.DataFrame
        A copy of ``df`` with whitespace stripped from string cells.
    """
    df = df.copy()
    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].apply(lambda v: v.strip() if isinstance(v, str) else v)
    return df


def drop_fully_empty_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows where every value is missing/empty.

    Empty strings are treated as missing for this check.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.

    Returns
    -------
    pd.DataFrame
        A copy of ``df`` without fully-empty rows (index is reset).
    """
    df = df.copy()
    df = df.replace(r"^\s*$", pd.NA, regex=True)
    return df.dropna(how="all").reset_index(drop=True)


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Apply the standard cleaning pipeline to a dataframe.

    Runs, in order: normalise column names, strip whitespace,
    drop fully-empty rows.

    Parameters
    ----------
    df : pd.DataFrame
        Raw dataframe (e.g. read from an export).

    Returns
    -------
    pd.DataFrame
        Cleaned dataframe.
    """
    df = normalise_column_names(df)
    df = strip_whitespace(df)
    df = drop_fully_empty_rows(df)
    return df
