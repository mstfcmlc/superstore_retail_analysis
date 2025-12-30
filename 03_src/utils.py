import pandas as pd


def load_data(path: str) -> pd.DataFrame:
    """
    CSV dosyasını güvenli şekilde yükler.
    Encoding ve temel ayarları handle eder.
    """
    df = pd.read_csv(path, encoding="latin1")
    return df


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Kolon isimlerini:
    - lowercase
    - boşluk yerine underscore
    - özel karakterlerden arındırır
    """
    df.columns = (
        df.columns
        .str.lower()
        .str.strip()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )
    return df
