import pandas as pd

def to_csv(df: pd.DataFrame, filename: str):
    df.to_csv(filename, index=False)
    return f"Archivo guardado como {filename}"
