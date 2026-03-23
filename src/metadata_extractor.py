import pandas as pd
import hashlib
from src.category_detector import detect_category

def extract_metadata(file_path):
    df = pd.read_csv(file_path)

    dataset_hash = generate_dataset_hash(df)

    metadata = []
    total_rows = len(df)

    for column in df.columns:
        null_percentage = (df[column].isnull().sum() / total_rows) * 100
        unique_count = df[column].nunique()
        sample_values = df[column].dropna().astype(str).unique()[:3]

        metadata.append({
            "column_name": column,
            "data_type": str(df[column].dtype),
            "null_percentage": round(null_percentage, 2),
            "unique_count": unique_count,
            "sample_values": ", ".join(sample_values),
            "detected_category": detect_category(column)
        })

    return metadata, dataset_hash

def generate_dataset_hash(df):
    dataset_string = df.to_csv(index=False)
    return hashlib.md5(dataset_string.encode()).hexdigest()

