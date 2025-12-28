import matplotlib.pyplot as plt


def plot_line(df, x, y, title="Line Chart"):
    """Biểu đồ đường"""
    plt.figure()
    plt.plot(df[x], df[y])
    plt.xlabel(x)
    plt.ylabel(y)
    plt.title(title)
    plt.show()


def plot_bar(df, x, y, title="Bar Chart"):
    """Biểu đồ cột"""
    plt.figure()
    plt.bar(df[x], df[y])
    plt.xlabel(x)
    plt.ylabel(y)
    plt.title(title)
    plt.show()


def plot_hist(df, column, bins=10, title="Histogram"):
    """Histogram – phân bố dữ liệu"""
    plt.figure()
    plt.hist(df[column], bins=bins)
    plt.xlabel(column)
    plt.ylabel("Số lượng")
    plt.title(title)
    plt.show()


def plot_scatter(df, x, y, title="Scatter Plot"):
    """Biểu đồ phân tán"""
    plt.figure()
    plt.scatter(df[x], df[y])
    plt.xlabel(x)
    plt.ylabel(y)
    plt.title(title)
    plt.show()


def plot_pie(df, column, title="Pie Chart"):
    """Biểu đồ tròn"""
    data = df[column].value_counts()
    plt.figure()
    plt.pie(data.values, labels=data.index, autopct="%1.1f%%")
    plt.title(title)
    plt.show()


def plot_box(df, column, title="Box Plot"):
    """Boxplot – phát hiện outlier"""
    plt.figure()
    plt.boxplot(df[column], vert=False)
    plt.xlabel(column)
    plt.title(title)
    plt.show()
