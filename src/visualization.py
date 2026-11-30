import plotly.express as px

SENTIMENT_COLORS = {
    "Positive": "#06B6D4",
    "Negative": "#FF2D78"
}

def create_sentiment_pie_chart(data, sentiment_column="sentiment"):
    if sentiment_column not in data.columns:
        raise ValueError(f"Kolom '{sentiment_column}' tidak ditemukan.")

    counts = (
        data[sentiment_column]
        .value_counts()
        .rename_axis("Sentiment")
        .reset_index(name="Jumlah")
    )

    fig = px.pie(
        counts,
        names="Sentiment",
        values="Jumlah",
        hole=0.6,
        color="Sentiment",
        color_discrete_map=SENTIMENT_COLORS,
        title="Distribusi Sentimen"
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
        textfont=dict(color="#FFFFFF", size=13, family="sans-serif"),
        marker=dict(line=dict(color="#121620", width=2))
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#F8FAFC", family="sans-serif"),
        title=dict(font=dict(size=16, color="#F8FAFC")),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.2,
            xanchor="center",
            x=0.5,
            font=dict(color="#94A3B8", size=12)
        ),
        margin=dict(t=50, b=40, l=20, r=20)
    )

    return fig

def create_sentiment_bar_chart(data, sentiment_column="sentiment"):
    if sentiment_column not in data.columns:
        raise ValueError(f"Kolom '{sentiment_column}' tidak ditemukan.")

    counts = (
        data[sentiment_column]
        .value_counts()
        .rename_axis("Sentiment")
        .reset_index(name="Jumlah")
    )

    fig = px.bar(
        counts,
        x="Sentiment",
        y="Jumlah",
        color="Sentiment",
        color_discrete_map=SENTIMENT_COLORS,
        title="Jumlah Ulasan Berdasarkan Sentimen",
        text="Jumlah"
    )

    fig.update_traces(
        textposition="outside",
        textfont=dict(color="#F8FAFC", size=13, family="sans-serif")
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#F8FAFC", family="sans-serif"),
        title=dict(font=dict(size=16, color="#F8FAFC")),
        xaxis=dict(
            title_text="Kategori Sentimen",
            showgrid=False,
            title_font=dict(color="#94A3B8", size=12),
            tickfont=dict(color="#F8FAFC", size=12)
        ),
        yaxis=dict(
            title_text="Jumlah Ulasan",
            gridcolor="#1E2536",
            zerolinecolor="#1E2536",
            title_font=dict(color="#94A3B8", size=12),
            tickfont=dict(color="#94A3B8", size=11)
        ),
        showlegend=False,
        margin=dict(t=50, b=20, l=20, r=20)
    )

    return fig
