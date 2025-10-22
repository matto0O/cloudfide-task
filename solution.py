import pandas as pd
import re

def add_virtual_column(df, rule, new_column):
    COLUMN_NAME_PATTERN = r'[A-Za-z_][A-Za-z_]'

    if not re.match(rf'^{COLUMN_NAME_PATTERN}*$', new_column):
        return pd.DataFrame() 

    rule = rule.strip()

    match = re.match(rf'^\s*({COLUMN_NAME_PATTERN}*)\s*([\+\-\*])\s*({COLUMN_NAME_PATTERN}*)\s*$', rule)
    if not match:
        return pd.DataFrame()

    col1, operator, col2 = match.groups()

    if col1 not in df.columns or col2 not in df.columns:
        return pd.DataFrame()

    if operator == '+':
        df[new_column] = df[col1] + df[col2]
    elif operator == '-':
        df[new_column] = df[col1] - df[col2]
    elif operator == '*':
        df[new_column] = df[col1] * df[col2]

    return df
