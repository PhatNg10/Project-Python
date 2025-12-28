import pandas as pd

# Tìm giá trị min
def column_min(df, column):
    return df[column].min()

# Tìm giá trị max
def column_max(df, column):
    return df[column].max()

# Tính trung bình
def column_mean(df, column):
    return df[column].mean()

# Tính tổng giá trị
def column_sum(df, column):
    return df[column].sum()

# Đếm số lượng values trong column
def column_countValues(df, column):
    return df[column].value_counts().sort_index()