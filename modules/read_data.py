import pandas as pd

# Đọc file .CSV
def read_csv(file_path, encoding='utf-8'): # Encoding để python biết cách giải mã ký tự trong file văn bản,
                                            # utf-8 ở đây để không lỗi khi import Tiếng Việt
    try:
        df = pd.read_csv(file_path, encoding=encoding)
        return df
    except FileNotFoundError:
        print("Không tìm thấy file!")
    except Exception as e:
        print(f"Lỗi khi đọc file CSV: {e}")
    return None # Trả về None nếu xảy ra bất kỳ lỗi trên

# Đọc file Excel
def read_excel(file_path, sheet_name=0): # Sheet_name là tham số dùng để chỉ định trang tính được đọc trong Excel
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        return df
    except Exception as e:
        print(f"Lỗi khi đọc file Excel: {e}")
        return None