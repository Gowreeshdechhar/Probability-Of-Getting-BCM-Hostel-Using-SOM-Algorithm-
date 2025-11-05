import pandas as pd
import re

def parse_income(value):
    """Convert messy income formats like '50,000', '49k', '20k' into clean numeric values."""
    if pd.isna(value):
        return None
    value = str(value).strip().lower()

    # Remove commas
    value = value.replace(',', '')

    # Handle 'k' suffix (e.g., '49k' → 49000)
    if 'k' in value:
        try:
            return float(re.sub(r'[^0-9.]', '', value)) * 1000
        except:
            return None

    # Try direct float conversion
    try:
        return float(re.sub(r'[^0-9.]', '', value))
    except:
        return None


def clean_student_data(filepath: str):
    df = pd.read_csv(filepath)

    # --- Clean Family_Income column ---
    df['Family_Income'] = df['Family_Income'].apply(parse_income)

    # --- Clean Distance column ---
    df['Distance_km'] = df['Distance_km'].astype(str).str.replace(' km', '', regex=False)
    df['Distance_km'] = pd.to_numeric(df['Distance_km'], errors='coerce')

    # --- Clean CGPA column ---
    df['CGPA'] = pd.to_numeric(df['CGPA'], errors='coerce')

    # --- Standardize Caste column ---
    if 'Category' in df.columns:
        df.rename(columns={'Category': 'Caste'}, inplace=True)
    df['Caste'] = df['Caste'].astype(str).str.upper()

    # --- Fill missing numeric values with median ---
    for col in ['Family_Income', 'Distance_km', 'CGPA']:
        df[col] = df[col].fillna(df[col].median())

    # --- Normalize numeric features ---
    numeric_cols = ['Family_Income', 'Distance_km', 'CGPA']
    df[numeric_cols] = (df[numeric_cols] - df[numeric_cols].min()) / (df[numeric_cols].max() - df[numeric_cols].min())

    return df
