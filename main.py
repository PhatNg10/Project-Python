import pandas as pd

from modules.read_data import read_csv
from modules.clean_data import remove_duplicates, handle_missing, clean_string, convert_to_boolean, convert_to_dataframe
from modules.stats import column_max, column_min, column_mean, column_countValues
from modules.normalize import min_max_normalize
from modules.visualize import *

# Đọc file StudentPerformance.csv
df = read_csv('dataset/StudentPerformance.csv')

# Làm sạch dữ liệu
df = remove_duplicates(df)
df = convert_to_boolean(df, 'Extracurricular Activities')
df = handle_missing(df)
df = clean_string(df)

# THỐNG KÊ
print('=====Thống kê theo từng cột=====')
# Hours Studied
print('-----Hours Studied-----')
print('Giá trị cao nhất của Hours Studied: ', column_max(df, 'Hours Studied'))
print('Giá trị thấp nhất của Hours Studied: ', column_min(df, 'Hours Studied'))
print('Giá trị trung bình của Hours Studied: ', column_mean(df, 'Hours Studied'))
print('----------------------------------------------\n')

# Previous Scores
print('-----Previous Scores-----')
print('Giá trị cao nhất của Previous Scores: ', column_max(df, 'Previous Scores'))
print('Giá trị thấp nhất của Previous Scores: ', column_min(df, 'Previous Scores'))
print('Giá trị trung bình của Previous Scores: ', column_mean(df, 'Previous Scores'))
print('----------------------------------------------\n')

# Extracurricular Activities
print('-----Extracurricular Activities-----')
counts = column_countValues(df, 'Extracurricular Activities')
print("Số lượng có đăng ký ngoại khoá: ", counts.get(True, 0))
print("Số lượng không đăng ký ngoại khoá: ", counts.get(False, 0))
print('----------------------------------------------\n')

# Sleep Hours
print('-----Sleep Hours-----')
print('Giá trị cao nhất của Sleep Hours: ', column_max(df, 'Sleep Hours'))
print('Giá trị thấp nhất của Sleep Hours: ', column_min(df, 'Sleep Hours'))
print('Giá trị trung bình của Sleep Hours: ', column_mean(df, 'Sleep Hours'))
print('----------------------------------------------\n')

# Sample Question Papers Practiced
print('-----Sample Question Papers Practiced-----')
print('Giá trị cao nhất của Sample Question Papers Practiced: ', column_max(df, 'Sample Question Papers Practiced'))
print('Giá trị thấp nhất của Sample Question Papers Practiced: ', column_min(df, 'Sample Question Papers Practiced'))
print('Giá trị trung bình của Sample Question Papers Practiced: ', column_mean(df, 'Sample Question Papers Practiced'))
print('----------------------------------------------\n')

# Performance Index
print('-----Performance Index-----')
print('Giá trị cao nhất của Performance Index: ', column_max(df, 'Performance Index'))
print('Giá trị thấp nhất của Performance Index: ', column_min(df, 'Performance Index'))
print('Giá trị trung bình của Performance Index: ', column_mean(df, 'Performance Index'))
print('----------------------------------------------\n')



# VẼ BIỂU ĐỒ
# Biểu đồ tròn so sánh tỉ lệ giữa sinh viên có đăng ký lớp ngoại khoá và không
plot_pie(df, 'Extracurricular Activities', 'Biểu đồ tỉ lệ sinh viên có đăng ký lớp ngoại khoá')

# Biểu đồ hist thống kê phân bổ giờ học của sinh viên
plot_hist(df, 'Hours Studied', title='Biểu đồ số giờ học của sinh viên')

# Xếp loại và thống kê Previous Score của sinh viên
df_nor = min_max_normalize(df, ['Previous Scores'])

bins = [0, 0.4, 0.8, 1]
labels = ['Kém', 'Trung bình', 'Xuất sắc']

    # Tạo ra column 'Năng lực' mới chứa các đánh giá
df_nor['Năng lực'] = pd.cut(df_nor['Previous Scores'], bins=bins, labels=labels, include_lowest=True)
level_counts = column_countValues(df_nor, 'Năng lực')
plot_df = convert_to_dataframe(level_counts, 'Năng lực', 'Số lượng')

plot_bar(plot_df, x="Năng lực", y="Số lượng", title='Đánh giá sinh viên theo Previous Scores (đã chuẩn hoá)')