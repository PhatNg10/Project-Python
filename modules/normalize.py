import pandas as pd

# Chuẩn hoá Min-Max: (x - min) / (max - min)
def min_max_normalize(df, columns=None):
    df_nor = df.copy()
    # Nếu không điền columns từ đầu, hàm sẽ tự động tìm các columns có dạng số
    if columns is None:
        columns = df_nor.select_dtypes(include = "number").columns
        
    for col in columns:
        min_val = df_nor[col].min()
        max_val = df_nor[col].max()
        
        # Nếu giá trị thấp nhất trong cột không phải là giá trị cao nhất thì thực hiện chuẩn hoá
        if max_val != min_val:
            df_nor[col] = (df_nor[col] - min_val) / (max_val - min_val) # df_nor[col] là Series chứa các values trong column
    return df_nor

# Chuẩn hoá Z-Score: (x - mean) / std
def z_score_normalize(df, columns=None):
    df_nor = df.copy()
    if columns is None:
        columns = df_nor.select_dtypes(include = "number").columns
    for col in columns:
        mean = df_nor[col].mean()
        std = df_nor[col].std()
        
        if std != 0:
            df_nor[col] = (df_nor[col] - mean) / std
    return df_nor