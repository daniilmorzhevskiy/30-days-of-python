# Группировка и агрегация в pandas.
# DataFrame -> https://pandas.pydata.org/docs/reference/frame.html
# groupby -> https://pandas.pydata.org/docs/user_guide/groupby.html
import pandas as pd

def average_by(records, group_col, value_col):
    df = pd.DataFrame(records)
    return df.groupby(group_col)[value_col].mean().to_dict()
