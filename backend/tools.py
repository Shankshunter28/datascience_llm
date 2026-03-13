import pandas as pd
import requests

def analyzer_dataset(file_path):
    df = pd.read_csv(file_path)

    rows = df.shape[0]
    columns = df.shape[1]
    missing = df.isnull().sum().to_dict()

    summary = {
        "rows" : rows,
        "columns" : columns,
        "missing_values" : missing
    }

    return summary