import pandas as pd

# Hàm xoá các dòng trùng lặp
def remove_duplicates(df):
    return df.drop_duplicates()

# Hàm xử lý dữ liệu thiếu
def handle_missing(df, method="drop"):
    if method == "drop":
        return df.dropna()  # Xoá các dòng chứa NaN
    elif method == "mean()":
        return df.fillna(df.mean(numeric_only=True))    # Điền giá trị trung bình ( cho cột số )
    else:
        raise ValueError("Phương pháp xử lý missing không hợp lệ!")
    
# Chuẩn hoá dữ liệu dạng chuỗi
def clean_string(df):
    for col in df.select_dtypes(include="object").columns:
        df[col] = (df[col].str.strip().str.lower())
    return df

# Ép kiểu dữ liệu cho một cột
def convert_dtype(df, column, dtype):
    df[column] = df[column].astype(dtype)
    return df

# Chuyển hoá dữ liệu sang Boolean
def convert_to_boolean(df, column, default=None):
    mapping = {"yes": True, "no": False}
    
    df[column] = (df[column].str.strip().str.lower().map(mapping))
    if default is not None:
        df[column] = df[column].fillna(default)
        
    return df

# Chuyển dữ liệu Serias sang Dataframe
def convert_to_dataframe(sr, label_col='Label', value_col='Count'):
    df = sr.reset_index()
    df.columns = [label_col, value_col]
    return df