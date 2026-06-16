"""Main Streamlit entry point for the Bhubaneswar REO scorecard."""

from pathlib import Path

import pandas as pd
import streamlit as st

import ai_chat
import charts
import data
import scoring


def _load_css():
    """Injects custom CSS overrides from assets/style.css."""
    css_path = Path(__file__).parent / "assets" / "style.css"
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def _chart_note(key):
    """Renders a styled layman explanation below a chart."""
    st.markdown(
        f'<div class="chart-note">{charts.CHART_NOTES[key]}</div>',
        unsafe_allow_html=True,
    )


def _ask_ai(question, df):
    """Sends a question to Groq and appends the result to chat history."""
    with st.spinner("Thinking..."):
        answer = ai_chat.get_ai_response(question, df)
    st.session_state.chat_history.append({"q": question, "a": answer})
    st.session_state.chat_history = st.session_state.chat_history[-10:]


st.set_page_config(
    page_title="Bhubaneswar Market Intelligence",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

_load_css()

df_raw = data.get_data()
df = scoring.compute_scores(df_raw)
localities = df["Locality"].tolist()
tiers = ["HIGH", "MEDIUM", "WATCH"]
param_cols = {
    "Appreciation": "N_Appreciation",
    "Affordability": "N_Affordability",
    "Infrastructure": "N_Infrastructure",
    "Demand Growth": "N_Demand",
    "Future Dev": "N_Future_Dev",
    "Price Value": "N_Price_Value",
}

st.markdown(
    """
    <div class="hero-banner">
        <h2>Bhubaneswar Micro-Market Opportunity Scorecard</h2>
        <p>A data-driven framework for residential real estate investment · May 2026</p>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)
c1.metric("Total Localities", 20)
c2.metric("Top Score", "78.3 (Tamando)")
c3.metric("Avg Price/sqft", "₹5,385")

tab1, tab2, tab3, tab4 = st.tabs(
    ["📊 Scorecard", "🔍 Compare", "📈 Explore", "🤖 AI Chat"]
)

with tab1:
    selected_tiers = st.multiselect("Filter by Tier", tiers, default=tiers)
    filtered = df[df["Tier"].isin(selected_tiers)].sort_values("Rank")
    table_cols = [
        "Rank", "Locality", "Score", "Tier",
        "Price_Per_Sqft", "Price_Appreciation_Pct",
    ]

    def _tier_style(val):
        """Returns CSS for tier badge colouring in the dataframe."""
        color = data.TIER_COLORS.get(val, "#333")
        return f"background-color: {color}; color: white"

    left, right = st.columns([0.4, 0.6])
    with left:
        styled = filtered[table_cols].style.map(_tier_style, subset=["Tier"])
        st.dataframe(styled, width="stretch", hide_index=True)
    with right:
        st.plotly_chart(charts.bar_chart_scores(df), width="stretch")
        _chart_note("bar")

    st.subheader("Sensitivity Analysis — Top 5 by Scenario")
    sens = scoring.sensitivity_analysis(df_raw)
    sens_rows = [
        {"Scenario": name, **{f"#{i+1}": loc for i, loc in enumerate(locs)}}
        for name, locs in sens.items()
    ]
    st.dataframe(pd.DataFrame(sens_rows), width="stretch", hide_index=True)

with tab2:
    selected = st.multiselect(
        "Select 2–3 localities to compare",
        localities,
        default=["Tamando", "Jatni", "Damana"],
        max_selections=3,
    )
    if len(selected) >= 2:
        st.plotly_chart(charts.radar_chart(df, selected), width="stretch")
        _chart_note("radar")
        compare = df[df["Locality"].isin(selected)].set_index("Locality")
        comp_table = compare[list(param_cols.values())].rename(
            columns={v: k for k, v in param_cols.items()}
        ).round(1)
        st.dataframe(comp_table, width="stretch")
    else:
        st.info("Please select at least 2 localities to compare.")

with tab3:
    fc1, fc2, fc3 = st.columns(3)
    pmin, pmax = int(df["Price_Per_Sqft"].min()), int(df["Price_Per_Sqft"].max())
    amin, amax = float(df["Price_Appreciation_Pct"].min()), float(
        df["Price_Appreciation_Pct"].max()
    )
    with fc1:
        price_range = st.slider("Price/sqft range (₹)", pmin, pmax, (pmin, pmax))
    with fc2:
        appr_range = st.slider("Appreciation % range", amin, amax, (amin, amax))
    with fc3:
        explore_tiers = st.multiselect("Tier", tiers, default=tiers, key="explore_tier")

    df_filtered = df[
        (df["Price_Per_Sqft"].between(*price_range))
        & (df["Price_Appreciation_Pct"].between(*appr_range))
        & (df["Tier"].isin(explore_tiers))
    ]
    st.metric("Localities matching filters", len(df_filtered))
    st.plotly_chart(charts.scatter_matrix(df_filtered), width="stretch")
    _chart_note("scatter")
    st.plotly_chart(charts.map_chart(df_filtered), width="stretch")
    _chart_note("map")

with tab4:
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.caption("Powered by Groq (free tier) · llama-3.1-8b-instant")
    st.markdown("**Try an example**")

    examples = [
        "Which locality has the best value for money?",
        "Why does Patia score lower than Tamando?",
        "What should I look at in the ₹4,000–5,000/sqft range?",
    ]
    ex_cols = st.columns(3)
    for i, (col, example) in enumerate(zip(ex_cols, examples)):
        if col.button(example, key=f"ex_{i}", width="stretch"):
            _ask_ai(example, df)
            st.rerun()

    with st.container(height=420, border=False):
        if st.session_state.chat_history:
            for entry in st.session_state.chat_history:
                with st.chat_message("user", avatar="🧑"):
                    st.markdown(entry["q"])
                with st.chat_message("assistant", avatar="📊"):
                    st.markdown(entry["a"])
        else:
            st.markdown(
                '<p class="chat-empty">Ask anything about Bhubaneswar localities — '
                "scores, prices, tiers, or investment advice.</p>",
                unsafe_allow_html=True,
            )
    question = st.chat_input("Message Bhubaneswar REO Assistant...")
    if question and question.strip():
        _ask_ai(question.strip(), df)
        st.rerun()

st.markdown("---")
st.caption(
    "Data: 99acres · MagicBricks · Housing.com · OdishaRERA · "
    "BDA Master Plan · May 2026 | Nishant Prusty & Pratik Dash"
)
