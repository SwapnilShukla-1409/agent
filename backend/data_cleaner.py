import pandas as pd
import re

def clean_column_names(df):
    """Cleans column names to be SQL-friendly."""
    columns = []
    for i, col in enumerate(df.columns):
        # If column is unnamed, give it a generic name
        if 'Unnamed' in str(col):
            col = f'column_{i}'
        # Use a regex to keep only alphanumeric characters and underscores
        clean_col = re.sub(r'[^0-9a-zA-Z_]', '', str(col).lower().replace(' ', '_'))
        columns.append(clean_col)
    df.columns = columns
    return df

def clean_data(df):
    """Performs comprehensive data cleaning on a DataFrame."""
    # 1. Clean column names
    df = clean_column_names(df)

    # 2. Handle missing values
    for col in df.columns:
        # For numeric columns, fill missing values with the median
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        # For object/categorical columns, fill missing values with the mode
        else:
            mode_value = df[col].mode()
            fill_value = mode_value.iloc[0] if not mode_value.empty else 'missing'
            df[col] = df[col].fillna(fill_value)
            # Trim whitespace from string data
            df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

    # 3. Correct data types (example: try to convert objects to numeric where possible)
    for col in df.columns:
        if df[col].dtype == 'object':
            try:
                # Try converting the entire column to numeric
                df[col] = pd.to_numeric(df[col])
            except (ValueError, TypeError):
                # If conversion fails for any value, keep the column as object type
                pass

    return df
