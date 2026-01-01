import pandas as pd

def load_data(path: str, encoding: str = "latin1") -> pd.DataFrame:
    """
    Load CSV data safely.
    Parameters
    ----------
    path : str - File path of the CSV file
    encoding : str, optional - File encoding (default is latin1)
    Returns : pd.DataFrame - Loaded dataframe
    """
    try:
        df = pd.read_csv(path, encoding=encoding)
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {path}")
    except Exception as e:
        raise RuntimeError(f"Error while loading data: {e}")

def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names.
    - lowercase
    - strip whitespace
    - replace spaces and special characters with underscore
    Parameters
    ----------
    df : pd.DataFrame
    Returns : pd.DataFrame - Dataframe with cleaned column names
    """
    df = df.copy()

    df.columns = (
        df.columns
        .str.lower()
        .str.strip()
        .str.replace(r"[^\w]+", "_", regex=True)
    )
    return df

def basic_info(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate basic dataframe profiling summary.
    Returns : pd.DataFrame - Summary including dtype, missing count, 
    missing ratio and unique values
    """
    summary = pd.DataFrame({
        "dtype": df.dtypes,
        "missing_count": df.isna().sum(),
        "missing_ratio": df.isna().mean(),
        "unique_values": df.nunique()
    })
    return summary


def split_columns(df: pd.DataFrame):
    """
    Split dataframe columns into numeric and categorical.
    Returns : tuple[list, list] - numeric_columns, categorical_columns
    """
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    categorical_cols = df.select_dtypes(exclude="number").columns.tolist()

    return numeric_cols, categorical_cols

def missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze missing values in dataframe.
    """
    missing = df.isna().sum()
    missing = missing[missing > 0]

    return (
        pd.DataFrame({
            "missing_count": missing,
            "missing_ratio": missing / len(df)
        })
        .sort_values("missing_ratio", ascending=False)
    )

def detect_outliers_iqr(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """
    Detect outliers using IQR method.
    Parameters
    ----------
    df : pd.DataFrame
    columns : list
    Returns : pd.DataFrame - Outlier count per column
    """
    outlier_summary = {}
    for col in columns:
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
        outlier_summary[col] = len(outliers)

    return pd.DataFrame.from_dict(outlier_summary, orient="index", columns=["outlier_count"])


import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def plot_numeric_distribution(
    df,
    column,
    save_fig=False,
    output_dir="../04_figures"
):
    plt.figure(figsize=(8, 4))
    sns.histplot(df[column], kde=True)
    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")

    if save_fig:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        plt.savefig(f"{output_dir}/{column}_distribution.png", bbox_inches="tight")

    plt.show()


import matplotlib.pyplot as plt
import seaborn as sns
def plot_profit_by_discount_and_category(
    df,
    discount_col="discount_bin",
    profit_col="profit",
    category_col="category",
    save_fig=False,
    output_path="../04_figures/profit_by_discount_category.png"
):
    """
    Plots profit distribution by discount level for each category
    using violin plots in separate facets.
    """

    g = sns.catplot(
        data=df,
        x=discount_col,
        y=profit_col,
        col=category_col,
        kind="violin",
        inner="quartile",
        height=4,
        aspect=1,
        cut=0
    )

    g.set_titles("{col_name}")
    g.set_axis_labels("Discount Level", "Profit")

    plt.suptitle(
        "Profit Distribution by Discount Level Across Product Categories",
        y=1.05,
        fontsize=14
    )

    if save_fig:
        g.savefig(output_path, dpi=300, bbox_inches="tight")

    plt.show()




print("utils.py loaded")