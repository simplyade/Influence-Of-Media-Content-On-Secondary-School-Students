import plotly.express as px

def plot_consumption_hist(df, column, title):
    """Creates a histogram for media frequency."""
    fig = px.histogram(df, x=column, color="Gender", barmode="group",
                       labels={column: "Frequency (1-5)"},
                       title=title, color_discrete_sequence=px.colors.qualitative.Safe)
    fig.update_layout(bargap=0.2)
    return fig

def plot_correlation_scatter(df, x_col, y_col):
    """Creates a scatter plot with an OLS regression line."""
    fig = px.scatter(df, x=x_col, y=y_col, trendline="ols",
                     labels={x_col: "Media Consumption", y_col: "Religious Practice Score"},
                     title=f"Relationship: {x_col} vs {y_col}")
    return fig