import matplotlib.pyplot as plt

def bar_chart(df, title):
    fig, ax = plt.subplots()
    ax.bar(df.iloc[:, 0], df.iloc[:, 1])
    ax.set_title(title)
    ax.set_ylabel("Total ventas")
    ax.set_xlabel(df.columns[0])
    plt.xticks(rotation=45)
    return fig
