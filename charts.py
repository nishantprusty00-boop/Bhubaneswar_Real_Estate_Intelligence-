"""Plotly chart builders for the REO dashboard."""

import plotly.express as px
import plotly.graph_objects as go

NAVY = "#0F2C5E"
TEAL = "#0D7C6E"
AMBER = "#C47D0E"
RED = "#B03A2E"
TIER_COLORS = {"HIGH": TEAL, "MEDIUM": AMBER, "WATCH": RED}

_LAYOUT = dict(
    font=dict(family="sans-serif", color=NAVY, size=13),
    paper_bgcolor="white",
    plot_bgcolor="#F4F7FC",
    legend=dict(font=dict(color=NAVY, size=12)),
    margin=dict(l=60, r=40, t=60, b=50),
)

_AXIS_FONT = dict(tickfont=dict(color=NAVY, size=12), title_font=dict(color=NAVY, size=13))

CHART_NOTES = {
    "bar": (
        "<strong>What this shows:</strong> Each bar is a locality ranked by its overall "
        "opportunity score (0–100). <strong>Green</strong> = HIGH tier (strong buy), "
        "<strong>amber</strong> = MEDIUM (selective), <strong>red</strong> = WATCH (caution). "
        "Longer bars mean better relative opportunity."
    ),
    "radar": (
        "<strong>What this shows:</strong> A side-by-side profile of up to 3 localities "
        "across six factors: price growth, affordability, roads/connectivity, buyer demand, "
        "upcoming projects, and value for money. A larger shape means stronger performance "
        "on that factor (each axis is scaled 0–10)."
    ),
    "scatter": (
        "<strong>What this shows:</strong> Each bubble is a locality. "
        "<strong>Left</strong> = cheaper per sqft, <strong>right</strong> = pricier. "
        "<strong>Higher</strong> = faster annual price growth. "
        "<strong>Bigger bubbles</strong> = more future development activity. "
        "Dashed lines mark the city median — the top-left area (cheap + fast growth) "
        "is often the sweet spot."
    ),
    "map": (
        "<strong>What this shows:</strong> Geographic view of all localities. "
        "<strong>Bigger dots</strong> = higher opportunity score. "
        "Colours match tier (green / amber / red). Hover over any dot for the name, "
        "score, and price per sqft."
    ),
}


def _apply_layout(fig, title):
    """Applies shared layout styling, dark-readable text, and title to a figure."""
    layout = {**_LAYOUT, "title": dict(text=title, font=dict(color=NAVY, size=16))}
    fig.update_layout(**layout)
    fig.update_layout(hoverlabel=dict(font_color=NAVY, bgcolor="white", bordercolor="#D5DEEA"))
    fig.update_xaxes(**_AXIS_FONT, gridcolor="#D5DEEA", linecolor=NAVY, zerolinecolor="#D5DEEA")
    fig.update_yaxes(**_AXIS_FONT, gridcolor="#D5DEEA", linecolor=NAVY, zerolinecolor="#D5DEEA")
    return fig


def bar_chart_scores(df):
    """Builds a horizontal tier-coloured bar chart of locality scores."""
    plot_df = df.sort_values("Score", ascending=True)
    fig = px.bar(
        plot_df,
        x="Score",
        y="Locality",
        orientation="h",
        color="Tier",
        color_discrete_map=TIER_COLORS,
        text="Score",
    )
    fig.update_traces(
        texttemplate="%{text:.1f}",
        textposition="outside",
        textfont=dict(color=NAVY, size=12),
    )
    fig.update_layout(
        showlegend=True,
        yaxis=dict(showgrid=False, tickfont=dict(color=NAVY, size=12)),
        xaxis=dict(tickfont=dict(color=NAVY, size=12), title="Opportunity Score"),
    )
    return _apply_layout(fig, "Opportunity Score by Locality")


def radar_chart(df, selected_localities):
    """Builds a radar chart comparing normalised metrics for localities."""
    categories = [
        "Appreciation",
        "Affordability",
        "Infrastructure",
        "Demand Growth",
        "Future Dev",
        "Price Value",
    ]
    n_cols = [
        "N_Appreciation",
        "N_Affordability",
        "N_Infrastructure",
        "N_Demand",
        "N_Future_Dev",
        "N_Price_Value",
    ]
    palette = [TEAL, AMBER, NAVY]
    fig = go.Figure()
    for i, loc in enumerate(selected_localities):
        row = df.loc[df["Locality"] == loc].iloc[0]
        values = [row[c] for c in n_cols]
        values.append(values[0])
        fig.add_trace(
            go.Scatterpolar(
                r=values,
                theta=categories + [categories[0]],
                name=loc,
                line_color=palette[i % len(palette)],
                fill="toself",
                opacity=0.6,
            )
        )
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10],
                tickfont=dict(color=NAVY, size=11),
                gridcolor="#D5DEEA",
            ),
            angularaxis=dict(tickfont=dict(color=NAVY, size=12)),
            bgcolor="#F4F7FC",
        ),
        showlegend=True,
    )
    return _apply_layout(fig, "Locality Comparison Radar")


def scatter_matrix(df):
    """Builds a bubble scatter of price vs appreciation with median guides."""
    med_x = df["Price_Per_Sqft"].median()
    med_y = df["Price_Appreciation_Pct"].median()
    fig = px.scatter(
        df,
        x="Price_Per_Sqft",
        y="Price_Appreciation_Pct",
        size=df["Future_Dev_Score"] * 10,
        color="Tier",
        color_discrete_map=TIER_COLORS,
        hover_data={"Locality": True, "Score": ":.1f", "Tier": True},
        size_max=40,
    )
    fig.add_vline(x=med_x, line_dash="dash", line_color=NAVY, opacity=0.5)
    fig.add_hline(y=med_y, line_dash="dash", line_color=NAVY, opacity=0.5)
    fig.update_layout(showlegend=True)
    return _apply_layout(fig, "Opportunity Matrix: Appreciation vs Affordability")


def map_chart(df):
    """Builds an OpenStreetMap scatter map of locality opportunity scores."""
    fig = px.scatter_mapbox(
        df,
        lat="Lat",
        lon="Lng",
        size=df["Score"] / 10,
        color="Tier",
        color_discrete_map=TIER_COLORS,
        hover_name="Locality",
        hover_data={"Score": ":.1f", "Tier": True, "Price_Per_Sqft": True},
        size_max=30,
        mapbox_style="open-street-map",
        zoom=10,
        center={"lat": df["Lat"].mean(), "lon": df["Lng"].mean()},
    )
    fig.update_layout(margin=dict(l=0, r=0, t=40, b=0))
    return _apply_layout(fig, "Locality Opportunity Map")
